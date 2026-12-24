// Learning objective tracker: names are encrypted in the teacher's browser before they are saved, so the database never
// holds a readable name. A passphrase (chosen by the teacher, never sent anywhere) gives two keys:
//   - an AES-GCM key that encrypts the name
//   - an HMAC key that makes the pupil code: a stable code per pupil that can't be reversed or guessed without the passphrase
// The salt is random and not secret; it is stored with the teacher's tracker settings so the same passphrase gives the same keys.
(function (root) {
  "use strict";
  var subtle = (root.crypto || {}).subtle;
  var enc = new TextEncoder(), dec = new TextDecoder();
  var ITER = 310000;

  function b64(bytes) { var s = ""; for (var i = 0; i < bytes.length; i++) s += String.fromCharCode(bytes[i]); return btoa(s); }
  function unb64(s) { var bin = atob(s), out = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i); return out; }
  function hex(buf) { return Array.prototype.map.call(new Uint8Array(buf), function (b) { return ("0" + b.toString(16)).slice(-2); }).join(""); }

  // A new salt for a new tracker (16 random bytes), as base64
  function newSalt() { return b64(root.crypto.getRandomValues(new Uint8Array(16))); }

  // Two keys from the passphrase and salt
  function deriveKeys(passphrase, saltB64) {
    return subtle.importKey("raw", enc.encode(passphrase), "PBKDF2", false, ["deriveBits"]).then(function (base) {
      return subtle.deriveBits({ name: "PBKDF2", salt: unb64(saltB64), iterations: ITER, hash: "SHA-256" }, base, 512);
    }).then(function (bits) {
      var b = new Uint8Array(bits);
      return Promise.all([
        subtle.importKey("raw", b.slice(0, 32), "AES-GCM", false, ["encrypt", "decrypt"]),
        subtle.importKey("raw", b.slice(32, 64), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]),
      ]).then(function (k) { return { aes: k[0], hmac: k[1] }; });
    });
  }

  // Encrypt a name: random 12-byte IV, result is base64(iv + ciphertext)
  function encryptName(keys, name) {
    var iv = root.crypto.getRandomValues(new Uint8Array(12));
    return subtle.encrypt({ name: "AES-GCM", iv: iv }, keys.aes, enc.encode(name)).then(function (ct) {
      var out = new Uint8Array(12 + ct.byteLength); out.set(iv, 0); out.set(new Uint8Array(ct), 12);
      return b64(out);
    });
  }

  function decryptName(keys, text) {
    var all = unb64(text);
    return subtle.decrypt({ name: "AES-GCM", iv: all.slice(0, 12) }, keys.aes, all.slice(12)).then(function (pt) { return dec.decode(pt); });
  }

  // Stable pupil code: HMAC of the name and group. Same pupil, same code, on any device with the passphrase.
  function pupilCode(keys, name, group) {
    return subtle.sign("HMAC", keys.hmac, enc.encode(group + "|" + name.trim().replace(/\s+/g, " ").toLowerCase())).then(function (sig) { return hex(sig).slice(0, 32); });
  }

  root.LOCrypto = { newSalt: newSalt, deriveKeys: deriveKeys, encryptName: encryptName, decryptName: decryptName, pupilCode: pupilCode };
})(typeof window !== "undefined" ? window : globalThis);
