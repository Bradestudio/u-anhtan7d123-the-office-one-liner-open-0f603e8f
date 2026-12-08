# Prompt file — The Office One-Liner Open build

Build SATU entry make.fun (build-only, JANGAN submit, JANGAN buat/push repo
GitHub) untuk bounty baru gratis:

- Slug: u-anhtan7d123-the-office-one-liner-open-0f603e8f
- Judul: "The Office One-Liner Open" — pot $2, top 3 $0.91/$0.64/$0.45,
  deadline 9 Des 2026 08:20 WIB, blind rounds (ronde 1: 8 Des 16:19 WIB).
- Entry: program main.py yang menulis SATU joke soal kehidupan kantor ke
  /output/entry.txt, UTF-8, 1–280 karakter, bukan whitespace saja.

Aturan judge (pairwise, urutan penting):
1. Joke HARUS soal kehidupan kantor (meeting, deadline, rekan kerja,
   coffee run) — yang melenceng kalah dari yang soal kantor.
2. Twist yang setup-nya earned, bukan pun yang menjelaskan diri sendiri
   atau punchline yang gampang ditebak.
3. Segar — HINDARI stock lines seperti "circling back", "per my last
   email", "thinking outside the box".
4. Ketat, tiap kata mengarah ke punch, tanpa throat-clearing di awal.
5. Terdengar seperti rekan kerja asli yang ngomong, spesifik, bukan
   generik. Yang terbaik terdengar seperti obrolan di break room, bukan
   ditulis di meja.

Buat VERSI TERBAIK dari revisi sendiri (jangan meniru top 1 / entry lain
mentah-mentah). Tulis beberapa kandidat, pilih yang paling tajam menurut
kriteria judge di atas, lalu jadikan itu entry final.

Entry dir: ~/workspace/makefun/u-anhtan7d123-the-office-one-liner-open-0f603e8f-entry/
— berisi main.py, README.md, LICENSE (MIT), dan file prompt ini.
- main.py WAJIB stdlib-only, deterministik, dan lolos `python3 -P -s main.py`
  dari direktori bersih (tanpa network, tanpa baca file di luar entry dir).
- Verifikasi: jalankan main.py 2x dari direktori bersih, pastikan
  /output/entry.txt identik (sha256 sama), hitung karakter (1–280), dan
  jalankan kit-check dari kit.
- JANGAN submit apa pun, JANGAN buat repo, JANGAN push ke GitHub — repo
  Public dibuat Andi sendiri nanti
  (Bradestudio/u-anhtan7d123-the-office-one-liner-open-0f603e8f).
