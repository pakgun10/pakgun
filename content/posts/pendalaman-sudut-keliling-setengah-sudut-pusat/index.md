---
weight: 1
title: "Mengapa Sudut Keliling Setengah dari Sudut Pusat? Pendalaman Teorema Lingkaran"
date: 2026-12-05T00:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Pendalaman teorema sudut keliling untuk kelas IX: segitiga sama kaki di dalam lingkaran menjelaskan mengapa sudut keliling selalu setengah sudut pusat yang menghadap busur yang sama, lengkap dengan kasus diameter, akibat sudut siku-siku Thales, dan tiga kesalahan yang paling sering saya temukan."
featuredImage: "featured-image.png"

tags: ["Sudut Keliling", "Sudut Pusat", "Lingkaran", "Pendalaman", "Kelas IX"]
categories: ["Matematika"]

math:
  enable: true
---

Di kelas IX, ada satu kalimat yang hampir selalu saya tulis di papan tanpa saya jelaskan asal-usulnya: sudut keliling sama dengan setengah sudut pusat yang menghadap busur yang sama. Murid mencatat, menghafal, lalu minggu depannya tertukar lagi: yang mana yang dibagi dua, yang mana yang dikali dua. Saya tidak menyalahkan mereka. Dulu, waktu pertama kali mengajar lingkaran, saya pun hanya menyuruh menghafal. Sampai suatu sore saya menggambar ulang sebuah segitiga di dalam lingkaran dan baru sadar: jawabannya ada di dua jari-jari yang sama panjang.

<!--more-->

## Dua sudut, satu busur

Sebelum membuktikan apa pun, saya selalu memastikan murid melihat dulu siapa yang sedang dibandingkan. Sudut pusat adalah sudut yang titik sudutnya tepat di pusat lingkaran, sebut saja $O$. Sudut keliling adalah sudut yang titik sudutnya menempel di lingkaran, sebut saja $C$. Keduanya menghadap busur yang sama, busur $AB$.

Ambil contoh yang mudah diingat: sudut pusat $\angle AOB = 80^\circ$. Maka sudut keliling yang menghadap busur $AB$ yang sama, $\angle ACB$, besarnya $40^\circ$. Setengahnya, persis. Tetapi mengapa harus setengah? Di sinilah segitiga sama kaki masuk.

## Bukti yang paling mudah: lewat diameter

Kasus yang paling mudah dibuktikan adalah ketika salah satu sisi sudut keliling itu adalah diameter. Misalkan garis $AC$ adalah diameter, jadi $C$ dan $A$ berseberangan melewati pusat $O$. Perhatikan segitiga $OBC$. Sisi $OB$ adalah jari-jari, dan sisi $OC$ juga jari-jari. Dua sisi sama panjang, jadi segitiga $OBC$ adalah segitiga sama kaki, dan sudut-sudut alasnya sama besar: $\angle OBC = \angle OCB$.

Sekarang hitung. Sudut pusat $\angle AOB = 80^\circ$, maka sudut yang bersebelahan dengannya, $\angle BOC$, adalah $180^\circ - 80^\circ = 100^\circ$ karena $AOC$ garis lurus. Jumlah sudut segitiga $OBC$ adalah $180^\circ$, jadi kedua sudut alasnya berbagi sisa $80^\circ$ sama rata: masing-masing $40^\circ$. Sudut keliling $\angle ACB$ itu tidak lain adalah $\angle OCB$, yaitu $40^\circ$. Setengah dari $80^\circ$, terbukti — bukan karena rumus berkata begitu, melainkan karena dua jari-jari yang sama panjang memaksa segitiga itu menjadi sama kaki.

## Dua kasus yang tersisa

Tentu tidak semua sudut keliling punya sisi yang berupa diameter. Ada dua kemungkinan lain: pusat lingkaran berada di dalam sudut keliling, atau berada di luar sudut keliling. Keduanya ternyata kembali ke kasus diameter tadi.

Kalau pusat $O$ berada di dalam sudut keliling, saya tarik garis dari titik keliling $C$ melewati $O$ sampai menembus lingkaran di sisi seberang. Garis itu adalah diameter, dan ia membelah sudut keliling menjadi dua bagian, masing-masing kasus diameter yang sudah kita buktikan. Jumlahkan keduanya, dan sudut keliling utuh itu setengah dari sudut pusat utuh.

Kalau pusat $O$ berada di luar sudut keliling, caranya sama: tarik diameter dari $C$, lalu kurangkan. Sudut keliling yang besar dikurangi sudut keliling yang kecil, dan sudut pusatnya pun dikurangi dengan cara yang sama. Hasilnya tetap setengah. Tiga kasus selesai, dan teoremanya berlaku untuk semua posisi titik keliling. Akibat yang langsung mengikuti: semua sudut keliling yang menghadap busur yang sama besarnya sama, karena semuanya setengah dari sudut pusat yang sama.

## Akibat yang paling sering keluar di soal

Akibat yang paling terkenal adalah sudut keliling yang menghadap diameter. Sudut pusat yang menghadap diameter adalah sudut lurus, $180^\circ$. Setengahnya adalah $90^\circ$. Jadi setiap sudut keliling yang menghadap diameter pasti siku-siku. Inilah yang sering disebut teorema Thales, dan di soal ia muncul dengan banyak penyamaran: segitiga di dalam lingkaran dengan satu sisi sebagai diameter, atau titik di lingkaran yang dihubungkan ke ujung-ujung diameter.

Contoh cepat yang sering saya pakai di kelas: sudut pusat $\angle AOB = 120^\circ$, maka sudut keliling yang menghadap busur $AB$ adalah $60^\circ$. Lalu saya balik pertanyaannya: kalau sudut kelilingnya $55^\circ$, berapa sudut pusatnya? Jawabannya $110^\circ$. Dua arah ini harus sama-sama lancar, karena soal di ujian sering menanyakan arah yang kedua.

## Tiga kesalahan yang paling sering saya temukan

Kesalahan pertama adalah mengira semua sudut keliling setengah dari sudut pusat mana pun. Bukan. Syaratnya satu: menghadap busur yang sama. Sudut keliling yang menghadap busur $AB$ tidak ada hubungannya dengan sudut pusat yang menghadap busur $CD$. Saya selalu meminta murid menelusuri busurnya dulu dengan jari sebelum membagi dua.

Kesalahan kedua adalah menukar arah: mengira sudut pusat yang setengah dari sudut keliling. Padahal sudut pusat selalu yang lebih besar, karena titik sudutnya di tengah dan busurnya direngkuh dari dekat. Kalau hasil hitungannya membuat sudut pusat lebih kecil dari sudut keliling, pasti ada yang terbalik.

Kesalahan ketiga adalah lupa sudut pusat refleks, yaitu sudut pusat yang lebih dari $180^\circ$. Busur yang besar punya sudut pusat refleks, dan sudut keliling yang menghadap busur besar itu setengah dari sudut refleks tersebut. Misalnya sudut pusat refleks $240^\circ$, maka sudut keliling yang menghadap busur besarnya $120^\circ$. Murid yang hanya mengenal sudut pusat yang kecil akan menjawab $60^\circ$. Dua sudut keliling yang menghadap busur kecil dan busur besar dari tali busur yang sama selalu berjumlah $180^\circ$, dan itu bisa dipakai untuk memeriksa jawaban: $60^\circ + 120^\circ = 180^\circ$.

## Kegiatan lima menit di kelas

Kegiatan yang paling ampuh menurut saya justru yang paling sederhana. Saya minta murid menggambar satu lingkaran, memilih satu busur, lalu menandai sudut pusatnya dan tiga sudut keliling yang berbeda di busur yang berhadapan. Mereka mengukur keempat sudut itu dengan busur derajat dan menulis hasilnya di tabel kecil. Hampir selalu ada yang berseru duluan: tiga sudut kelilingnya sama semua, dan semuanya setengah dari sudut pusat.

Setelah itu barulah saya menulis buktinya di papan, pelan-pelan, dengan segitiga sama kaki yang tadi. Rumus yang ditemukan sendiri lalu dibuktikan bersama jauh lebih lama tinggalnya daripada rumus yang sekadar disalin dari papan.

## Penutup

Sudut keliling setengah dari sudut pusat bukan aturan yang turun dari langit. Ia akibat langsung dari satu fakta sederhana: semua jari-jari sama panjang, sehingga segitiga yang terbentuk di dalam lingkaran selalu sama kaki. Begitu murid melihat segitiga itu, teorema lingkaran berhenti menjadi hafalan dan berubah menjadi sesuatu yang masuk akal — dan sesuatu yang masuk akal jauh lebih sulit dilupakan daripada sesuatu yang sekadar dihafal.
