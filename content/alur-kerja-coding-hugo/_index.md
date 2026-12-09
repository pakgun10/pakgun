---
title: "Alur Kerja Coding Pak Gun"
date: 2026-12-09T07:00:00+07:00
draft: false
---

<style>
.akc {
        --bg: #eef1f5;
        --surface: #ffffff;
        --surface-soft: #f6f8fa;
        --ink: #152a42;
        --ink-soft: #46586c;
        --line: #d8dfe7;
        --navy: #1e3a5f;
        --navy-deep: #12263f;
        --gold: #b8860b;
        --gold-bright: #d4a017;
        --gold-soft: #f7ecd2;
        --shadow: 0 18px 40px -18px rgba(18, 38, 63, 0.35);
        --radius: 20px;
      }
@media (prefers-color-scheme: dark) {
.akc {
          --bg: #0b141f;
          --surface: #14222f;
          --surface-soft: #1a2a3a;
          --ink: #e9eef4;
          --ink-soft: #a9b8c7;
          --line: #2a3c4e;
          --navy: #7fa8d0;
          --navy-deep: #dcebf8;
          --gold: #e3b83e;
          --gold-bright: #eec95c;
          --gold-soft: #2e2a18;
          --shadow: 0 18px 40px -18px rgba(0, 0, 0, 0.7);
        }
}
.akc .wrap {
        max-width: 1080px;
        margin: 0 auto;
        padding: 40px 20px 8px;
      }
.akc .hero {
        display: grid;
        grid-template-columns: 1.15fr 0.85fr;
        gap: 44px;
        align-items: center;
        background: var(--surface);
        border: 1px solid var(--line);
        border-radius: 28px;
        padding: 44px;
        box-shadow: var(--shadow);
        overflow: hidden;
        position: relative;
      }
.akc .hero::before {
        content: "";
        position: absolute;
        inset: 0 auto 0 0;
        width: 6px;
        background: linear-gradient(180deg, var(--gold-bright), var(--navy));
      }
.akc .hero-text .label {
        display: inline-block;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        color: var(--gold);
        background: var(--gold-soft);
        border-radius: 999px;
        padding: 6px 14px;
        margin-bottom: 18px;
      }
.akc .hero-text h1 {
        margin: 0 0 16px;
        font-size: clamp(1.9rem, 4.5vw, 2.9rem);
        font-weight: 800;
        line-height: 1.15;
        letter-spacing: -0.01em;
        color: var(--navy-deep);
      }
.akc .hero-text h1 .accent { color: var(--gold); }
.akc .hero-text p {
        margin: 0 0 14px;
        font-size: 1.02rem;
        color: var(--ink-soft);
        max-width: 34em;
      }
.akc .hero-text p strong { color: var(--ink); }
.akc .hero-text .sign {
        margin-top: 22px;
        font-weight: 700;
        color: var(--navy-deep);
      }
.akc .hero-text .sign span {
        display: block;
        font-weight: 500;
        font-size: 0.9rem;
        color: var(--ink-soft);
      }
.akc .hero-photo { position: relative; }
.akc .hero-photo::after {
        content: "";
        position: absolute;
        inset: 14px -14px -14px 14px;
        border: 2px solid var(--gold-bright);
        border-radius: 24px;
        z-index: 0;
      }
.akc .hero-photo img {
        position: relative;
        z-index: 1;
        display: block;
        width: 100%;
        aspect-ratio: 4 / 4.4;
        object-fit: cover;
        object-position: 50% 30%;
        border-radius: 24px;
      }
.akc .cards-head {
        margin: 44px 4px 18px;
        display: flex;
        align-items: baseline;
        justify-content: space-between;
        gap: 16px;
        flex-wrap: wrap;
      }
.akc .cards-head h2 {
        margin: 0;
        font-size: 1.35rem;
        font-weight: 800;
        color: var(--navy-deep);
      }
.akc .cards-head p {
        margin: 0;
        color: var(--ink-soft);
        font-size: 0.95rem;
      }
.akc .cards {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 22px;
      }
.akc .card {
        display: flex;
        flex-direction: column;
        background: var(--surface);
        border: 1px solid var(--line);
        border-radius: var(--radius);
        padding: 28px;
        text-decoration: none;
        color: inherit;
        box-shadow: 0 10px 26px -16px rgba(18, 38, 63, 0.3);
        transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
      }
.akc .card:hover, .akc .card:focus-visible {
        transform: translateY(-4px);
        border-color: var(--gold-bright);
        box-shadow: var(--shadow);
        outline: none;
      }
.akc .card-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 16px;
      }
.akc .card-num {
        font-size: 2rem;
        font-weight: 800;
        line-height: 1;
        color: var(--surface);
        background: var(--navy);
        border-radius: 14px;
        width: 52px;
        height: 52px;
        display: grid;
        place-items: center;
      }
@media (prefers-color-scheme: dark) {
.akc .card-num { color: #0e1a28; background: var(--gold-bright); }
}
.akc .card-tag {
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: var(--gold);
        border: 1px solid var(--gold-bright);
        border-radius: 999px;
        padding: 5px 12px;
      }
.akc .card h3 {
        margin: 0 0 10px;
        font-size: 1.28rem;
        font-weight: 800;
        line-height: 1.3;
        color: var(--navy-deep);
      }
.akc .card p {
        margin: 0 0 18px;
        color: var(--ink-soft);
        font-size: 0.97rem;
      }
.akc .flow {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 6px;
        margin: 0 0 22px;
        padding: 14px;
        background: var(--surface-soft);
        border: 1px solid var(--line);
        border-radius: 14px;
        font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
        font-size: 0.8rem;
      }
.akc .flow .step { font-weight: 600; color: var(--ink); white-space: nowrap; }
.akc .flow .arrow { color: var(--gold); font-weight: 700; }
.akc .card .go {
        margin-top: auto;
        display: inline-flex;
        align-items: center;
        gap: 8px;
        font-weight: 700;
        color: var(--navy);
        min-height: 44px;
      }
.akc .card .go .arr {
        display: inline-grid;
        place-items: center;
        width: 30px;
        height: 30px;
        border-radius: 50%;
        background: var(--gold-bright);
        color: #fff;
        font-size: 1rem;
        transition: transform 0.18s ease;
      }
.akc .card:hover .go .arr, .akc .card:focus-visible .go .arr { transform: translateX(4px); }
.akc footer {
        margin: 40px 4px 28px;
        padding-top: 18px;
        border-top: 1px solid var(--line);
        color: var(--ink-soft);
        font-size: 0.88rem;
        text-align: center;
      }
@media (max-width: 760px) {
.akc .wrap { padding: 20px 14px 4px; }
.akc .hero {
          grid-template-columns: 1fr;
          gap: 26px;
          padding: 28px 22px;
        }
.akc .hero-photo { max-width: 340px; }
.akc .hero-photo img { aspect-ratio: 4 / 3.4; }
.akc .cards { grid-template-columns: 1fr; }
.akc .cards-head { margin-top: 32px; }
}
@media (prefers-reduced-motion: reduce) {
.akc .card, .akc .card .go .arr { transition: none; }
.akc .card:hover, .akc .card:focus-visible { transform: none; }
}
.akc .akc-back { margin: 0 0 18px; font-weight: 600; }
.akc .akc-back a { text-decoration: none; }
</style>

<div class="akc">
<div class="wrap">
<section class="hero">
<div class="hero-text">
<span class="label">Beranda</span>

<p>
Selamat datang. Halaman ini merangkum cara saya membangun aplikasi
bersama Muse — dari repo kosong sampai <strong>live di VPS</strong>.
</p>
<p>
Ada dua model alur. Bedanya hanya di urutan:
<strong>Model 1 mulai dari GitHub</strong>, sedangkan
<strong>Model 2 mulai dari lokal</strong> — kode diuji dulu di laptop,
baru naik ke GitHub dan VPS. Silakan pilih salah satu.
</p>
<p class="sign">
Gunanto, S.Pd.
<span>Guru Matematika · SMPN 1 Punggur, Lampung Tengah</span>
</p>
</div>
<div class="hero-photo">
<img
src="foto-pak-gun.jpg"
alt="Foto Pak Gun duduk di bangku taman sambil membaca koran, mengenakan jas abu-abu gelap"
/>
</div>
</section>

<div class="cards-head">
<h2>Pilih model alurnya</h2>
<p>Klik kartu untuk membuka langkah-langkah lengkapnya.</p>
</div>

<section class="cards">
<a class="card" href="/alur-kerja-coding-hugo/model-1/">
<div class="card-top">
<span class="card-num">1</span>
<span class="card-tag">GitHub dulu</span>
</div>
<h3>Alur Kerja Model 1 Coding Pak Gun</h3>
<p>
Repo dibuat dulu di GitHub. Muse meng-clone dan mengerjakan kodenya,
lalu push. VPS tinggal pull, install, dan live. Laptop lokal menjadi
salinan cadangan sekaligus tempat uji di localhost.
</p>
<div class="flow" aria-label="Urutan singkat Model 1">
<span class="step">Repo GitHub</span><span class="arrow">→</span>
<span class="step">Clone</span><span class="arrow">→</span>
<span class="step">Coding</span><span class="arrow">→</span>
<span class="step">Push</span><span class="arrow">→</span>
<span class="step">VPS pull</span><span class="arrow">→</span>
<span class="step">Live</span>
</div>
<span class="go">Buka alur Model 1 <span class="arr" aria-hidden="true">→</span></span>
</a>

<a class="card" href="/alur-kerja-coding-hugo/model-2/">
<div class="card-top">
<span class="card-num">2</span>
<span class="card-tag">Lokal dulu</span>
</div>
<h3>Alur Kerja Model 2 Coding Pak Gun</h3>
<p>
Dibalik dari Model 1: repo dan kode dikerjakan dulu, lalu diuji di
laptop lokal lewat localhost. Kalau sudah beres, baru push ke GitHub,
dan VPS pull sampai live.
</p>
<div class="flow" aria-label="Urutan singkat Model 2">
<span class="step">Repo</span><span class="arrow">→</span>
<span class="step">Muse</span><span class="arrow">→</span>
<span class="step">Laptop lokal</span><span class="arrow">→</span>
<span class="step">GitHub</span><span class="arrow">→</span>
<span class="step">VPS</span><span class="arrow">→</span>
<span class="step">Live</span>
</div>
<span class="go">Buka alur Model 2 <span class="arr" aria-hidden="true">→</span></span>
</a>
</section>

</div>
</div>
