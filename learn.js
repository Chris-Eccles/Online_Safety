/* Learning routines, loaded on every page by a11y.js and active on worksheets, preps and homework only.
   1. Three quick questions from earlier lessons (worksheets and preps).
   2. A worked answer before the first written question (worksheets).
   3. A confidence rating and "next time I will" line at the end, shown again on the next piece of work.
   None of it is marked. The reflection on a worksheet or homework goes to the teacher with the hand-in. */
(function () {
  "use strict";
  var p = location.pathname.replace(/\.html$/, "");
  var m = p.match(/^\/gcse\/(ws\/)?((?:a12|y9|y10)-t\d-l\d\d)$/);
  var kind = m ? (m[1] ? "ws" : "prep") : /^\/hw(\/[a-z0-9]+)?$/.test(p) ? "hw" : "";
  if (!kind) return;
  var slug = m ? m[2] : (p.split("/")[2] || new URLSearchParams(location.search).get("c") || "hw");

  /* Recall: [question, answer], always from lessons taught before this one */
  var RECALL = {
    "a12-t2-l11": [["What is a parity bit used for?", "To detect errors in transmitted data: the bit is set so the total number of 1s is even (or odd)."], ["State the difference between lossy and lossless compression.", "Lossless can rebuild the original exactly; lossy permanently removes some data."], ["What does the XOR gate output for inputs 1 and 1?", "0. XOR gives 1 only when the inputs differ."]],
    "a12-t3-l01": [["Why was Unicode introduced as well as ASCII?", "ASCII has too few codes; Unicode can represent far more characters and languages."], ["A check digit is added to a number. What is it for?", "To detect errors made when the number is typed or scanned."], ["Convert hexadecimal 2F to denary.", "47 (2 × 16 + 15)."]],
    "a12-t3-l02": [["What is an entity identifier?", "An attribute, or set of attributes, that uniquely identifies each instance of an entity."], ["How is a many-to-many relationship resolved?", "With a link entity, giving two one-to-many relationships."], ["What is a foreign key?", "An attribute in one relation that is the primary key of another."]],
    "a12-t3-l03": [["State the rule for first normal form.", "Every attribute holds a single (atomic) value and there are no repeating groups."], ["What must be removed to move from 2NF to 3NF?", "Non-key attributes that depend on other non-key attributes."], ["What is a composite key?", "A key made of two or more attributes."]],
    "a12-t3-l04": [["When is A NAND B equal to 0?", "Only when A and B are both 1."], ["Which two gates make a half adder?", "XOR for the sum and AND for the carry."], ["Which normal form removes partial key dependencies?", "Second normal form."]],
    "a12-t3-l05": [["Simplify A + A·B.", "A (absorption)."], ["Simplify A + ¬A.", "1."], ["In a logic expression, which is applied first: AND or OR?", "AND, after NOT and brackets."]],
    "a12-t3-l06": [["Write ¬(A + B) with the NOT on single letters.", "¬A·¬B."], ["Write ¬(A·B) with the NOT on single letters.", "¬A + ¬B."], ["Simplify A·(A + B).", "A (absorption)."]],
    "a12-t3-l07": [["What is the denary value of the two's complement byte 11111011?", "−5."], ["In unsigned fixed point, what is 0101.1100?", "5.75."], ["What is the range of an 8-bit two's complement integer?", "−128 to 127."]],
    "a12-t3-l08": [["In floating point, what does the exponent tell you?", "How many places to move the binary point (right if positive, left if negative)."], ["What is the denary value of the 4-bit two's complement number 1101?", "−3."], ["What is the denary value of the mantissa 0.1100000?", "0.75."]],
    "a12-t3-l09": [["How does a normalised positive mantissa start?", "0.1"], ["How does a normalised negative mantissa start?", "1.0"], ["State one reason for normalising.", "It gives the most precision for the number of bits (and a single representation for each value)."]],
    "a12-t3-l10": [["In floating point, what do more exponent bits give you?", "A larger range of values."], ["What do more mantissa bits give you?", "Greater precision."], ["Why can 0.1 not be stored exactly in binary?", "Its binary expansion recurs for ever, so it has to be rounded or truncated."]],
    "y9-t1-l01": [["Name one input device.", "For example keyboard, mouse, microphone, scanner or touchscreen."], ["Name one output device.", "For example monitor, speaker, printer or headphones."], ["Give one example of a computer that is built into another machine.", "For example a washing machine, microwave or car."]],
    "y9-t1-l02": [["What do the letters IPO stand for?", "Input, process, output."], ["A calculator adds two numbers. Which stage is the adding?", "Process."], ["Name the part of a computer that carries out the processing.", "The CPU (processor)."]],
    "y10-t1-l08": [["What are the only two digits used in binary?", "0 and 1."], ["How many bits are in one byte?", "8."], ["Why do computers use binary?", "Their circuits have two states, on and off."]]
  };

  /* Worked answers: different figures from the sheet's own questions. [question, steps, takeaway] */
  var WORKED = {
    "a12-t2-l11": ["Explain why sending a Vernam key alongside the message would make the encryption useless. [2]", ["The same key is needed to decrypt, because XOR with the key reverses XOR with the key.", "So anyone who intercepts both can XOR them together and read the plaintext."], "State the fact, then say what follows from it for this case."],
    "a12-t3-l01": ["Loan(MemberID, BookID) is used as the identifier for a library loan. Describe one limitation. [1]", ["A member could borrow the same book again on a later date, which would repeat the identifier, so only one loan of that book per member can be stored."], "Name the real event that the key cannot record."],
    "a12-t3-l02": ["Pet(PetID (key), PetName, OwnerID, OwnerPhone). Explain why this is not in 3NF and fix it. [3]", ["OwnerPhone depends on OwnerID, which is not the key: that breaks 3NF.", "Pet(PetID (key), PetName, OwnerID)", "Owner(OwnerID (key), OwnerPhone). OwnerID stays in Pet as the foreign key."], "Name the dependency, split it out, keep the foreign key."],
    "a12-t3-l03": ["Library(CopyID (key), ISBN, Title). State one problem with this design. [2]", ["The title depends on the ISBN, so it is stored again for every copy of the book.", "If the title is corrected in one row but not the others, the data becomes inconsistent."], "Say what is repeated, then what goes wrong because of it."],
    "a12-t3-l04": ["Simplify X·Y + X·¬Y. [2]", ["X·(Y + ¬Y)    factorise", "X·1    because Y + ¬Y = 1", "X    identity"], "One rule per line, with its name."],
    "a12-t3-l05": ["Write ¬(P + ¬Q) with every NOT on a single letter. [2]", ["¬P · ¬¬Q    De Morgan's law", "¬P · Q    double negation"], "Break the bar, change the operator, then tidy double NOTs."],
    "a12-t3-l06": ["Simplify ¬(¬X + ¬Y) + X·¬Y. [3]", ["X·Y + X·¬Y    De Morgan, then double negation", "X·(Y + ¬Y)    factorise", "X    because Y + ¬Y = 1"], "Each line earns credit, so do not skip steps."],
    "a12-t3-l07": ["Find the denary value of mantissa 0.1010000 with exponent 0011. [2]", ["Exponent 0011 = 3.", "Move the point 3 places right: 0101.0000", "Value = 5"], "Exponent first, then move the point, then read place values."],
    "a12-t3-l08": ["Normalise mantissa 0.0011000 with exponent 0100. [2]", ["A positive normalised mantissa starts 0.1, so shift left 2 places: 0.1100000", "Take 2 from the exponent: 4 − 2 = 2, which is 0010.", "Check: 0.75 × 2² = 3, and 0.1875 × 2⁴ = 3."], "Check that the value has not changed."],
    "a12-t3-l09": ["A format moves one bit from the mantissa to the exponent. Explain the effect. [2]", ["The exponent can take larger positive and negative values, so the range increases.", "The mantissa has one bit fewer, so values are stored with less precision."], "Link each change in bits to range or precision."],
    "a12-t3-l10": ["The true value is 2.5 and the stored value is 2.4. Find the relative error as a percentage. [2]", ["Absolute error = 2.5 − 2.4 = 0.1", "Relative error = 0.1 ÷ 2.5 = 0.04 = 4%"], "Divide by the true value, not the stored one."],
    "y9-t1-l01": ["Give one input, process and output for a self-service checkout. [3]", ["Input: the barcode is scanned.", "Process: the price is looked up and added to the total.", "Output: the total is shown on the screen."], "Each stage names what happens to the data in that system."],
    "y9-t1-l02": ["Give an example of selection when using a phone. [2]", ["If the passcode is correct, the phone unlocks,", "otherwise it shows an error and stays locked."], "Selection needs a condition and what happens as a result."],
    "y10-t1-l08": ["Convert the denary number 77 into 8-bit binary. [2]", ["Place values: 128 64 32 16 8 4 2 1", "77 = 64 + 8 + 4 + 1", "01001101"], "Show the additions and keep the leading zero."]
  };

  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  var KEY = "abity-learn-" + kind + "-" + slug, S = get(KEY) || { r: {} };

  window.abityReflect = function () { return { confidence: S.conf, next: S.next || "" }; };

  var css = el("style", "", ".lrn{border:1.5px solid rgba(100,116,139,.35);border-radius:14px;padding:14px 16px;margin:16px 0;text-align:left}.lrn h3{margin:0 0 4px;font-size:1.05em}.lrn p{margin:6px 0}.lrn ol{margin:8px 0;padding-left:22px}.lrn li{margin:8px 0}.lrn button{font:inherit;cursor:pointer;border:1.5px solid rgba(100,116,139,.45);background:none;color:inherit;border-radius:999px;padding:5px 14px;margin:4px 6px 0 0;min-height:36px}.lrn button[aria-pressed=true]{background:#1d4ed8;border-color:#1d4ed8;color:#fff}.lrn textarea,.lrn input{font:inherit;width:100%;box-sizing:border-box;border:1.5px solid rgba(100,116,139,.45);border-radius:10px;padding:9px;background:none;color:inherit}.lrn .ans{display:block;margin-top:4px}.lrn .ans b{display:block}.lrn .why{opacity:.8;font-size:.93em}");
  document.head.appendChild(css);

  function recall() {
    var qs = RECALL[slug]; if (!qs) return null;
    var box = el("section", "lrn", "<h3>Before you start: 3 quick recall questions</h3><p class=\"why\">From earlier lessons. Answer from memory first, then check. These are not marked.</p>");
    box.id = "lrn-recall";
    var list = el("ol");
    qs.forEach(function (q, i) {
      var li = el("li", "", esc(q[0]) + "<br>"), show = el("button", "", "Show answer");
      show.type = "button";
      function reveal() {
        show.remove();
        var a = el("span", "ans", "<b>" + esc(q[1]) + "</b>");
        [["Got it", 1], ["Not yet", 0]].forEach(function (c) {
          var b = el("button", "", c[0]); b.type = "button"; b.setAttribute("aria-pressed", String(S.r[i] === c[1]));
          b.onclick = function () { S.r[i] = c[1]; set(KEY, S); Array.prototype.forEach.call(a.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", String(x === b)); }); };
          a.appendChild(b);
        });
        li.appendChild(a);
      }
      show.onclick = reveal; li.appendChild(show); if (S.r[i] != null) reveal(); list.appendChild(li);
    });
    box.appendChild(list);
    return box;
  }
  function lastTime() {
    var n = get("abity-next");
    if (!n || !n.text || n.from === KEY) return null;
    var box = el("section", "lrn", "<h3>Last time you said you would:</h3><p>" + esc(n.text) + "</p>"); box.id = "lrn-last"; return box;
  }
  function worked() {
    var w = WORKED[slug]; if (!w) return null;
    var box = el("details", "lrn", "<summary><b>Worked answer: read this before you write</b></summary><p>" + esc(w[0]) + "</p><ol>" +
      w[1].map(function (s) { return "<li>" + esc(s) + "</li>"; }).join("") + "</ol><p class=\"why\">" + esc(w[2]) + "</p>");
    box.id = "lrn-worked"; box.open = true; return box;
  }
  function reflect() {
    var box = el("section", "lrn", "<h3>Before you finish</h3><p>How confident are you with today's topic?</p>");
    box.id = "lrn-reflect";
    var row = el("div"); row.setAttribute("role", "group"); row.setAttribute("aria-label", "Confidence");
    ["Not yet", "Getting there", "Confident"].forEach(function (t, i) {
      var b = el("button", "", t); b.type = "button"; b.setAttribute("aria-pressed", String(S.conf === i));
      b.onclick = function () { S.conf = i; set(KEY, S); Array.prototype.forEach.call(row.children, function (x) { x.setAttribute("aria-pressed", String(x === b)); }); };
      row.appendChild(b);
    });
    var label = el("label", "", "<p>Next time I will…</p>"), inp = el("input");
    inp.type = "text"; inp.maxLength = 160; inp.value = S.next || ""; inp.placeholder = "e.g. show each step of my working";
    inp.oninput = function () { S.next = inp.value; set(KEY, S); if (inp.value.trim()) set("abity-next", { text: inp.value.trim(), from: KEY }); };
    label.appendChild(inp); box.appendChild(row); box.appendChild(label);
    if (kind !== "prep") box.appendChild(el("p", "why", "Your teacher sees these two answers when you hand in."));
    return box;
  }

  var made = {};
  function once(name, make) { if (!(name in made)) made[name] = make(); return made[name]; }
  function place(name, make, ref, after) {
    if (!ref || !ref.parentNode) return;
    var n = once(name, make);
    if (n && !n.isConnected) ref.parentNode.insertBefore(n, after ? ref.nextSibling : ref);
  }
  function run() {
    if (kind === "ws") {
      var first = document.querySelector("#ws .stage") || document.querySelector("#ws .q");
      place("last", lastTime, first); place("recall", recall, first);
      var ta = Array.prototype.filter.call(document.querySelectorAll("#ws .q textarea:not([data-code])"), function (t) { var q = t.closest(".q"); return q.getAttribute("data-t") !== "spot"; })[0];
      if (ta) place("worked", worked, ta.closest(".q"));
      var hand = document.getElementById("handin");
      if (hand) place("reflect", reflect, hand); else place("reflect", reflect, document.getElementById("summary"), true);
    } else if (kind === "prep") {
      var head = document.querySelector("#m1 .m-head");
      place("recall", recall, head, true); place("last", lastTime, head, true);
      var all = document.querySelectorAll(".mission"), end = all.length && all[all.length - 1].querySelector(":scope > .navrow");
      place("reflect", reflect, end);
    } else {
      var btn = document.getElementById("submit"), qs = document.getElementById("questions");
      if (qs && qs.children.length) { place("last", lastTime, qs); if (btn) place("reflect", reflect, btn); }
    }
  }
  var queued = false;
  new MutationObserver(function () { if (queued) return; queued = true; setTimeout(function () { queued = false; run(); }, 60); })
    .observe(document.body, { childList: true, subtree: true });
  run();
})();
