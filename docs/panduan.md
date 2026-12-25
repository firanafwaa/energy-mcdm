# Panduan penelitian

Buka Terminal di folder proyek. Jalankan `python3 mcdm.py` di Mac atau `py mcdm.py` di Windows. Buka **results/R17.csv** dengan Excel. Semua kode DEMO adalah perusahaan fiktif.

## Cara membaca satu baris

Cari DEMO_15. Di antara 17 perusahaan contoh, perusahaan ini urutan kedua menurut VIKOR dan ketiga menurut TOPSIS serta EDAS. Q yang lebih kecil lebih baik. CC dan AS yang lebih besar lebih baik. Kolom compromise menunjukkan apakah perusahaan termasuk solusi kompromi VIKOR. Angka Q, CC, dan AS memiliki arti berbeda sehingga tidak boleh dirata-ratakan begitu saja.

## Mengapa ada beberapa ukuran sampel?

P dan J menggunakan seluruh 25 perusahaan contoh. Delapan perusahaan tidak memiliki angka energi terbarukan untuk 2024. Program membiarkan bagian itu kosong dan menghitung J17 serta R17 untuk 17 perusahaan dengan data tiga tahun lengkap. R12 mengeluarkan lima perusahaan bertanda flag untuk melihat pengaruh kualitas sumber.

Untuk membahas pengaruh penambahan energi terbarukan, bandingkan J17 dengan R17. Keduanya memakai perusahaan yang sama dan intensitas energi hasil rekonsiliasi. Membandingkan J dengan R17 sekaligus mengubah sampel, bobot, dan indikator.

## Contoh hitung indikator tahunan

Misalkan pendapatan Rp2 miliar, energi 600 GJ, energi terbarukan 90 GJ, emisi 40 ton CO₂e, dan 20 dari 31 butir lingkungan diungkapkan. Setelah mengubah pendapatan menjadi 2.000 juta rupiah, diperoleh C1 = 600/2.000 = 0,30, C2 = 90/600 = 0,15, C3 = 40/2.000 = 0,02, dan C4 = 20/31 ≈ 0,6452. Contoh ini mengasumsikan total energi sudah direkonsiliasi. Hitung dahulu rasio per tahun, lalu ambil rata-rata tiga tahun.

## Uji sensitivitas

Jalankan `python3 mcdm.py --models R17 --v 0.8 --out results_v08`. Bandingkan kolom Q dan VIKOR dengan hasil awal. Nilai v yang lebih tinggi memperbesar peran total kekurangan S. CC dan AS seharusnya tetap.

Untuk data penelitian, gunakan salinan CSV di luar folder Git. Simpan juga hasilnya di luar folder Git. Lihat [kamus data](methods.md) untuk rincian satuan dan aturan nilai kosong. Jangan mengutip hasil simulasi sebagai temuan empiris.
