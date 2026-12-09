---
title: "Alur Kerja Model 1 Coding Pak Gun"
date: 2026-12-09T07:00:00+07:00
draft: false
---

<style>
.akc button, .akc [role="button"], .akc select, .akc summary, .akc input:not([type="checkbox"], .akc [type="radio"]) { min-height: 2rem; }
.akc {
        --bg: #f4f6f8;
        --surface: #ffffff;
        --ink: #16202b;
        --muted: #5b6b7a;
        --line: #d9e1e8;
        --accent: #0e6e5c;
        --accent-soft: #e2f2ee;
        --code-bg: #101c26;
        --code-ink: #c9e7dc;
        --chip-pakgun: #fdf3e0;
        --chip-pakgun-ink: #8a5d00;
        --chip-claude: #e7eefc;
        --chip-claude-ink: #2b4c9b;
        --chip-vps: #f3e8fb;
        --chip-vps-ink: #6d28a8;
        --chip-laptop: #fde4e4;
        --chip-laptop-ink: #9b2c2c;
        --chip-zed: #e0f2f1;
        --chip-zed-ink: #0f766e;
        --check: #0e6e5c;
      }
@media (prefers-color-scheme: dark) {
.akc {
          --bg: #0d141b;
          --surface: #16222d;
          --ink: #e8eef3;
          --muted: #93a5b5;
          --line: #2a3a48;
          --accent: #3ec9a7;
          --accent-soft: #12352c;
          --code-bg: #0a1219;
          --code-ink: #b7e6d5;
          --chip-pakgun: #3a2d10;
          --chip-pakgun-ink: #f0c35c;
          --chip-claude: #1d2c4d;
          --chip-claude-ink: #a9c2f5;
          --chip-vps: #2f1d47;
          --chip-vps-ink: #d3aef5;
          --chip-laptop: #47201d;
          --chip-laptop-ink: #f5aeae;
          --chip-zed: #123f3a;
          --chip-zed-ink: #7dd3c8;
          --check: #3ec9a7;
        }
}
.akc .wrap { max-width: 760px; margin: 0 auto; padding: 28px 18px 40px; }
.akc h1 { font-size: 1.65rem; margin: 0 0 6px; letter-spacing: -0.01em; }
.akc .lead { color: var(--muted); margin: 0 0 8px; font-size: 0.98rem; }
.akc .legend { display: flex; flex-wrap: wrap; gap: 8px; margin: 14px 0 26px; }
.akc .chip {
        display: inline-flex; align-items: center; gap: 6px;
        font-size: 0.78rem; font-weight: 600;
        padding: 4px 10px; border-radius: 999px; white-space: nowrap;
      }
.akc .chip::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: currentColor; }
.akc .chip-pakgun { background: var(--chip-pakgun); color: var(--chip-pakgun-ink); }
.akc .chip-Muse { background: var(--chip-Muse); color: var(--chip-claude-ink); }
.akc .chip-vps { background: var(--chip-vps); color: var(--chip-vps-ink); }
.akc .chip-laptop { background: var(--chip-laptop); color: var(--chip-laptop-ink); }
.akc .chip-zed { background: var(--chip-zed); color: var(--chip-zed-ink); }
.akc .head-chips { display: inline-flex; flex-wrap: wrap; gap: 6px; justify-content: flex-end; }
.akc .phase { margin: 30px 0 4px; display: flex; align-items: baseline; gap: 10px; }
.akc .phase h2 { font-size: 1.08rem; margin: 0; }
.akc .phase span { color: var(--muted); font-size: 0.85rem; }
.akc .steps { list-style: none; margin: 10px 0 0; padding: 0; position: relative; }
.akc .steps::before {
        content: ""; position: absolute; left: 17px; top: 14px; bottom: 14px;
        width: 2px; background: var(--line);
      }
.akc .step {
        position: relative; display: flex; gap: 14px;
        padding: 12px 0;
      }
.akc .num {
        flex: 0 0 36px; width: 36px; height: 36px; border-radius: 50%;
        background: var(--surface); border: 2px solid var(--accent);
        color: var(--accent); font-weight: 700; font-size: 0.95rem;
        display: flex; align-items: center; justify-content: center;
        position: relative; z-index: 1;
      }
.akc .body { flex: 1; min-width: 0; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 14px; }
.akc .head { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
.akc .head h3 { margin: 0; font-size: 1rem; }
.akc .body p { margin: 6px 0 0; font-size: 0.92rem; color: var(--ink); }
.akc .verify { margin-top: 8px; font-size: 0.87rem; color: var(--muted); display: flex; gap: 7px; align-items: flex-start; }
.akc .verify b { color: var(--check); font-weight: 700; flex: 0 0 auto; }
.akc .code {
        margin-top: 9px; background: var(--code-bg); color: var(--code-ink);
        border-radius: 8px; padding: 8px 12px 10px;
        font-family: ui-monospace, "Cascadia Mono", Consolas, monospace;
        font-size: 0.82rem;
      }
.akc .codebar { display: flex; justify-content: flex-end; margin-bottom: 4px; }
.akc .code code { white-space: pre-wrap; overflow-wrap: anywhere; display: block; }
.akc .copy {
        background: transparent; border: 1px solid rgba(255,255,255,0.25);
        color: #d7e6df; border-radius: 6px; font-size: 0.72rem;
        padding: 2px 10px; cursor: pointer; min-height: 28px;
        font-family: inherit;
      }
.akc .copy:active { background: rgba(255,255,255,0.15); }
.akc .note {
        margin-top: 30px; background: var(--accent-soft); border-radius: 12px;
        padding: 14px 16px; font-size: 0.92rem;
      }
.akc .note b { display: block; margin-bottom: 4px; }
.akc .note p { margin: 3px 0; }
.akc footer { margin-top: 26px; color: var(--muted); font-size: 0.82rem; text-align: center; }
@media (max-width: 480px) {
.akc h1 { font-size: 1.4rem; }
.akc .wrap { padding: 20px 14px 32px; }
}
.akc .akc-nav { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 28px; }
.akc .akc-nav a { display: inline-block; padding: 10px 18px; border-radius: 999px; border: 2px solid var(--accent); color: var(--accent); font-weight: 700; text-decoration: none; font-size: 0.92rem; }
.akc .akc-nav a:hover { background: var(--accent-soft); }
.akc .akc-back { margin: 0 0 18px; font-weight: 600; }
.akc .akc-back a { text-decoration: none; }
</style>

<div class="akc">
<p class="akc-back"><a href="/alur-kerja-coding-hugo/">&larr; Kembali ke Alur Kerja Coding</a></p>
<div class="wrap">

<p class="lead">Dari repo GitHub baru sampai aplikasi live di VPS, plus salinan di laptop untuk backup dan uji lokal — siapa mengerjakan apa, perintahnya, dan cara memastikan berhasil.</p>
<div class="legend">
<span class="chip chip-pakgun">Pak Gun</span>
<span class="chip chip-Muse">Muse (VM)</span>
<span class="chip chip-vps">Di VPS</span>
<span class="chip chip-laptop">Laptop Pak Gun</span>
<span class="chip chip-zed">+ Zed</span>
</div>

<div class="phase"><h2>Fase 1 — Persiapan</h2><span>sekali per repo baru</span></div>
<ol class="steps">
<li class="step">
<div class="num">1</div>
<div class="body">
<div class="head"><h3>Buat repo GitHub</h3><span class="chip chip-pakgun">Pak Gun</span></div>
<p>Repo baru di akun github, kosong — tanpa README, bisa public/private.</p>
</div>
</li>
<li class="step">
<div class="num">2</div>
<div class="body">
<div class="head"><h3>Buat deploy key</h3><span class="chip chip-Muse">Muse (VM)</span></div>
<p>Satu kunci SSH khusus untuk repo ini saja.</p>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519_&lt;repo&gt; -N ""</code></div>
</div>
</li>
<li class="step">
<div class="num">3</div>
<div class="body">
<div class="head"><h3>Pasang key di GitHub</h3><span class="chip chip-pakgun">Pak Gun</span></div>
<p>Tempel <i>public key</i> (.pub) di repo → Settings → Deploy keys. Centang <b>Allow write access</b>.</p>
<div class="verify"><b>✓ Cek:</b><span>Muse jalankan <code>git ls-remote</code> — daftar ref muncul, bukan error.</span></div>
</div>
</li>
<li class="step">
<div class="num">4</div>
<div class="body">
<div class="head"><h3>Alias SSH</h3><span class="chip chip-Muse">Muse (VM)</span></div>
<p>Alias <code>github-&lt;repo&gt;</code> ditambah ke <code>~/.ssh/config</code> — SSH dari VM ini hanya jalan lewat proxy, jadi push selalu pakai <code>-F /home/hatch/.ssh/config</code>.</p>
</div>
</li>
</ol>

<div class="phase"><h2>Fase 2 — Coding</h2><span>di VM Muse, berulang tiap perubahan</span></div>
<ol class="steps" start="5">
<li class="step">
<div class="num">5</div>
<div class="body">
<div class="head"><h3>Clone repo</h3><span class="chip chip-Muse">Muse (VM)</span></div>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>git clone git@github-&lt;repo&gt;:&lt;akun&gt;/&lt;repo&gt;.git</code></div>
</div>
</li>
<li class="step">
<div class="num">6</div>
<div class="body">
<div class="head"><h3>Ngoding &amp; uji lokal</h3><span class="chip chip-Muse">Muse (VM)</span></div>
<p>Kode ditulis dan diuji jalan dulu di VM sebelum dikirim.</p>
<div class="verify"><b>✓ Cek:</b><span>Build / tes lolos di lokal.</span></div>
</div>
</li>
<li class="step">
<div class="num">7</div>
<div class="body">
<div class="head"><h3>Commit &amp; push</h3><span class="chip chip-Muse">Muse (VM)</span></div>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>git add . &amp;&amp; git commit -m "pesan singkat"</code></div>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>git -c core.sshCommand="ssh -F /home/hatch/.ssh/config" push</code></div>
<div class="verify"><b>✓ Cek:</b><span>Commit terbaru tampil di halaman repo GitHub.</span></div>
</div>
</li>
</ol>

<div class="phase"><h2>Fase 3 — Deploy</h2><span>di VPS, oleh Pak Gun — dibantu Zed</span></div>
<ol class="steps" start="8">
<li class="step">
<div class="num">8</div>
<div class="body">
<div class="head"><h3>Pull di VPS</h3><span class="head-chips"><span class="chip chip-vps">Di VPS</span><span class="chip chip-zed">+ Zed</span></span></div>
<p>Dibantu Zed — folder proyek dibuka di Zed, perintah pull dijalankan dari terminalnya.</p>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>cd /opt/&lt;app&gt; &amp;&amp; git pull</code></div>
<div class="verify"><b>✓ Cek:</b><span><code>git log -1</code> — hash commit sama dengan yang di-push.</span></div>
</div>
</li>
<li class="step">
<div class="num">9</div>
<div class="body">
<div class="head"><h3>Install &amp; migrasi</h3><span class="head-chips"><span class="chip chip-vps">Di VPS</span><span class="chip chip-zed">+ Zed</span></span></div>
<p>Hanya bila ada dependensi atau skema DB baru — tetap lewat terminal Zed.</p>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>bun install &amp;&amp; bun run migrate</code></div>
</div>
</li>
<li class="step">
<div class="num">10</div>
<div class="body">
<div class="head"><h3>Restart &amp; live</h3><span class="head-chips"><span class="chip chip-vps">Di VPS</span><span class="chip chip-zed">+ Zed</span></span></div>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>sudo systemctl restart &lt;app&gt;</code></div>
<div class="verify"><b>✓ Cek:</b><span><code>systemctl status &lt;app&gt;</code> = active, lalu domain dibuka dan halaman tampil normal.</span></div>
</div>
</li>
</ol>

<div class="phase"><h2>Fase 4 — Lokal Laptop</h2><span>backup kode + uji di localhost — dibantu Zed</span></div>
<ol class="steps" start="11">
<li class="step">
<div class="num">11</div>
<div class="body">
<div class="head"><h3>Clone / pull di laptop</h3><span class="head-chips"><span class="chip chip-laptop">Laptop Pak Gun</span><span class="chip chip-zed">+ Zed</span></span></div>
<p>Salinan repo di laptop jadi backup kode di luar GitHub dan VPS. Dibantu Zed — repo dibuka di Zed, clone / pull dari terminalnya.</p>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>git clone &lt;url-repo&gt; &amp;&amp; cd &lt;repo&gt;</code></div>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>git pull</code></div>
<div class="verify"><b>✓ Cek:</b><span><code>git log -1</code> — hash commit sama dengan yang di-push.</span></div>
</div>
</li>
<li class="step">
<div class="num">12</div>
<div class="body">
<div class="head"><h3>Install dependensi</h3><span class="head-chips"><span class="chip chip-laptop">Laptop Pak Gun</span><span class="chip chip-zed">+ Zed</span></span></div>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>bun install</code></div>
</div>
</li>
<li class="step">
<div class="num">13</div>
<div class="body">
<div class="head"><h3>Jalankan &amp; uji di localhost</h3><span class="head-chips"><span class="chip chip-laptop">Laptop Pak Gun</span><span class="chip chip-zed">+ Zed</span></span></div>
<div class="code"><div class="codebar"><button class="copy" type="button">Salin</button></div><code>bun run dev</code></div>
<div class="verify"><b>✓ Cek:</b><span>Buka <code>http://localhost:&lt;port&gt;</code> — aplikasi tampil dan jalan normal, tanpa menyentuh versi live.</span></div>
</div>
</li>
</ol>

<div class="note">
<b>Catatan singkat</b>
<p>• Deploy selalu di tangan Pak Gun — Muse berhenti di push.</p>
<p>• Pull &amp; deploy di VPS maupun laptop sering dibantu Zed — proyek dibuka di Zed, perintah dijalankan dari terminalnya.</p>
<p>• Laptop hanya untuk backup &amp; uji — yang live tetap VPS.</p>
<p>• Satu repo = satu deploy key; kunci tidak dipakai lintas repo.</p>
<p>• Pola rilis mengikuti nama versi, mis. <code>20261206-dfba7cb</code> (tanggal + hash commit).</p>
</div>


<nav class="akc-nav">
<a href="/alur-kerja-coding-hugo/">&larr; Beranda</a>
<a href="/alur-kerja-coding-hugo/model-2/">Model 2 &rarr;</a>
</nav>
<footer>Alur baku GezyTech — repo → clone → push → pull → install → live → backup &amp; uji lokal.</footer>
</div>
</div>

<script>
document.querySelectorAll('.copy').forEach(function (btn) {
        btn.addEventListener('click', function () {
          var text = btn.closest('.code').querySelector('code').textContent.trim();
          if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(text).then(function () {
              btn.textContent = 'Tersalin';
              setTimeout(function () { btn.textContent = 'Salin'; }, 1500);
            });
          }
        });
      });
</script>
