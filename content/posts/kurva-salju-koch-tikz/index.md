---
weight: 1
title: "Kurva Salju Koch dengan TikZ: Fraktal dari Satu Aturan Sederhana"
date: 2026-12-10T09:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Menggambar kurva Koch dan puncak salju dengan TikZ: bagaimana satu aturan kecil yang diulang terus bisa membuat bentuk fraktal yang sempurna, dan bagaimana saya membawanya ke kelas."
featuredImage: "featured-image.png"
tags: ["TikZ", "Fraktal", "Barisan", "Kelas VIII", "Kelas IX"]
categories: ["Matematika"]

math:
  enable: true
---

Minggu lalu, di akhir jam pelajaran kelas VIII, ada murid saya yang bertanya entah dari mana asalnya: "Pak, ada nggak garis yang panjangnya tak terhingga tapi tetap muat di papan tulis?" Saya hampir menjawab "tidak ada, itu cuma karangan filsafat" — untung saya menahan diri. Pertanyaan itu justru pintu masuk yang saya cari-cari untuk satu topik yang lama ingin saya ajarkan: kurva Koch.

<!--more-->

## Satu garis, satu potongan, satu aturan

Kurva Koch dimulai dari hal paling membosankan: sebuah segmen garis lurus. Lalu ada satu aturan saja — bagi garis menjadi tiga bagian sama panjang, angkat bagian tengah menjadi puncak segitiga sama sisi, lalu hapus dasarnya. Selesai. Itu aturannya, tidak ada tambahan lain.

Yang membuatnya menarik adalah kalimat berikutnya: *lakukan hal yang sama pada setiap segmen hasil*. Keempat segmen tadi masing-masing dibagi tiga, bagian tengahnya masing-masing diangkat jadi puncak segitiga. Lalu ulangi lagi. Dan lagi. Setiap segmen baru selalu mematuhi aturan yang sama dengan asalnya.

![](gambar-iterasi-koch.png)
*Iterasi 0 sampai 2, lalu puncak salju lengkap yang lahir dari axiom $F{+}{+}F{+}{+}F$ — digambar dengan TikZ.*

Di papan tulis, saya menggambar dua iterasi dengan tangan dan kelas sudah mulai gelisah — segmen yang harus dipotong makin kecil dan jumlahnya meledak. Di sinilah TikZ masuk. Saya tidak perlu menggambar iterasi kelima dengan tangan; saya cukup menuliskan aturannya, dan mesin yang mengulanginya.

## Aturan itu bisa ditulis sebagai teks

Ada cara yang elegan untuk menuliskan aturan Koch: sistem Lindenmayer, atau L-system. Kita menyepakati huruf-huruf: `F` berarti "majukan satu langkah sambil menggambar", `+` berarti "belok kiri 60 derajat", dan `-` berarti "belok kanan 60 derajat". Aturan Koch kemudian menjadi satu baris:

$$F \;\to\; F + F - - F + F$$

Keempat `F` di sisi kanan adalah empat segmen hasil potongan tiga bagian. Dua tanda `-` berurutan adalah belok kanan 120 derajat — kemiringan puncak segitiga sama sisi. Keajaibannya: setiap kali kita mengganti setiap `F` dengan sisi kanan aturan itu, kita naik satu iterasi. Aksioma awalnya cuma `F`, satu garis. TikZ punya pustaka `lindenmayersystems` yang mengerti persis notasi ini:

```latex
\usetikzlibrary{lindenmayersystems}
\tikzset{
  koch/.style={
    l-system={rule set={F -> F+F--F+F}, axiom=F, order=#1, angle=60},
    step=3cm/(3^#1), draw=aksen
  }
}
\draw[koch=2] l-system;
```

Dua hal kecil yang perlu diperhatikan. Pertama, `order` adalah jumlah iterasi — jangan berharap TikZ menggambar "tak terhingga"; kita memilih berapa kali aturan diulang. Kedua, `step` saya buat menurun mengikuti $3^{order}$: setiap iterasi panjang totalnya bertambah $4/3$ kali, jadi kalau langkahnya tidak saya kecilkan, gambar kelima akan keluar dari kertas. Perhatikan bahwa $3^2$ di sini adalah panjang sisi awal dibagi sembilan — panjang satu segmen terkecil di iterasi kedua.

## Dari garis ke salju

Puncak salju lengkap lahir dari satu perubahan sekecil apa pun: aksioma. Daripada mulai dari satu garis, mulai dari tiga garis yang sudah membentuk segitiga sama sisi — ditulis `F++F++F` (dua belokan 120 derajat adalah sudut luar segitiga). Aturannya tetap sama persis, tidak diubah sama sekali. Tiga sisi yang masing-masing menggembung keluar, dan hasilnya bentuk yang setiap anak sekolah hafal: kepingan salju.

Triknya di TikZ, tiga sisi itu tidak digambar satu per satu; satu perintah `l-system` dengan aksioma `F++F++F` sudah menutup kurva sampai kembali ke titik mula. Labelnya saya tulis apa adanya di gambar supaya siswa melihat bahwa yang berubah hanyalah titik berangkat, bukan aturannya.

## Perhitungan yang mengejutkan

Bagian favorit saya di kelas adalah menghitung bersama. Setiap iterasi mengganti satu segmen dengan empat segmen yang sepertiga panjangnya. Jadi jika panjang awalnya $L$:

$$L_n = L \cdot \left(\frac{4}{3}\right)^n$$

Iterasi ke-10? Panjangnya $L \cdot \left(\frac{4}{3}\right)^{10} \approx 17{,}8\,L$. Iterasi ke-50 sudah melampaui panjang rute mobil saya ke sekolah dikalikan ribuan. Sementara itu, kelilingnya tumbuh tanpa henti, tetapi luas yang dikurung kurvanya justru mendekati bilangan berhingga — kurva itu "sesak" di dalam daerah yang luasnya cuma $8/5$ kali luas segitiga awal. Murid yang bertanya soal garis tak terhingga di awal pelajaran mendapat jawabannya dengan cara yang tidak dia duga: garisnya memang makin panjang tanpa berhenti, tapi tetap hidup manis di dalam kertas A4.

Kalau kelasnya siap, potongan terakhir ini layak disebut: jumlah sisi puncak salju di iterasi ke-$n$ adalah $3 \cdot 4^n$. Di iterasi kelima sudah 3.072 sisi. Tidak ada tangan manusia yang mau menggambar itu — dan justru di titik itulah siswa melihat kenapa komputer dan perintah pengulangan bukan main-main.

## Kenapa topik ini layak masuk jam pelajaran

Saya jujur: fraktal tidak ada di kisi-kisi. Tidak ada soal ujian yang menanyakan kurva Koch. Tetapi ada tiga hal yang diajaknya bicara tanpa dipaksa. Pertama, ide *rekursi* — aturan yang memanggil dirinya sendiri — yang nanti akan mereka temui lagi di informatika, di barisan, bahkan di cara menyelesaikan soal cerita berlapis. Kedua, perbandingan dan pangkat yang tumbuh nyata: $4/3$ kelihatannya angka jinak, tapi diulang lima puluh kali ia mengalahkan apa pun. Ketiga, dan paling saya suka: siswa melihat bahwa bentuk yang rumit sekali pun lahir dari aturan yang sederhana sekali. Itu pelajaran yang lebih dalam dari matematikanya sendiri.

Di kelas saya kemarin, murid yang bertanya di awal pelajaran akhirnya yang paling keras protes ketika bel berbunyi. "Pak, kalau aturannya diganti jadi 90 derajat jadi apa?" Besok saya akan buktikan dulu di layar sebelum menjawab — dengan TikZ, jawaban seperti itu tidak perlu saya karang, cukup saya tulis aturannya dan biarkan kurvanya bicara.

Sebelum menutup buku jurnal digital saya malam itu, saya sempat menulis satu refleksi singkat: kadang pertanyaan yang kelihatan melewatkan batas kurikulum justru adalah rencana pelajaran terbaik yang tidak pernah saya susun. Saya hanya perlu berani tidak langsung menjawabnya, dan memberi satu jam kelas untuk menyusuri aturannya bersama. Salju Koch mengingatkan saya bahwa matematika di sekolah tidak selalu harus berakhir pada jawaban; kadang ia cukup berakhir pada kekaguman — dan kekaguman itu, pengalaman saya, paling pintar menyelundupkan rumus ke kepala anak-anak tanpa mereka sadari sedang belajar.

> 📎 **Berkas TikZ lengkap:** [kurva-salju-koch.tex](tex/kurva-salju-koch.tex) — siap kompilasi (butuh paket `tikz`).
