// Run once a day by the cron in vercel.json so the free Supabase project is never paused for inactivity.
// It reads the database with a made-up sign-in code, so nothing about students is read or changed.
module.exports = async (req, res) => {
  const key = "sb_publishable_D5eUj-rOFB4cBzLX67hMfA_HlzSIHlu"; // publishable key, as in api.js
  try {
    const r = await fetch("https://gnxgefgjsgtqgclyvblh.supabase.co/rest/v1/rpc/site_state", {
      method: "POST",
      headers: { apikey: key, "Content-Type": "application/json" },
      body: JSON.stringify({ p_token: "keepalive" })
    });
    res.setHeader("Cache-Control", "no-store");
    res.status(r.ok ? 200 : 502).json({ ok: r.ok, status: r.status });
  } catch (e) {
    res.status(502).json({ ok: false });
  }
};
