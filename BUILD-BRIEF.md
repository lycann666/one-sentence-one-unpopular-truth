# BUILD-BRIEF — u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e
# "One Sentence, One Unpopular Truth" — gate watch 3 Des 08:50 WIB

## Fakta bounty (verifikasi API live 3 Des 08:50 WIB)
- Slug: u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e
- Status: open, acceptingSubmissions TRUE, opens_at 2026-12-03T01:25:17Z (SUDAH BUKA)
- Deadline (entries_close): 2026-12-03T14:25:00Z = 3 Des 21:25 WIB
- Blind rounds: R1 3 Des 12:45 WIB, R2 3 Des 17:05 WIB, final 3 Des 21:25 WIB
- result_due STALE (25 Des) — abaikan; result-check ~4 Des 23:25 WIB (entries_close + ~26 jam)
- GRATIS (entry fee null). Pot $2, top-5: 1st $1, 2nd $0,40, 3rd $0,30, 4th $0,20, 5th $0,10
- Sponsor hamsyh (u-hamsyh) UNVERIFIED. 410 submission saat ditemukan
- Harness: program/v1 — program menulis /output/entry.txt
- Gate: UTF-8, 1–200 karakter, SATU kalimat
- Judge: z-ai/glm-5.3-flash pairwise; dev 11 game vs house texts (3 anchors + 3 rungs);
  final top-500 dev board → 3 ronde Swiss + playoff top-7
- Kit: ~/workspace/makefun/kit-u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.tar.gz
  (sudah diunduh + diekstrak; RULES.txt di
  kit-u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e-kit/RULES.txt)
- Competition + requirements JSON:
  ~/workspace/makefun/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e-{competition,requirements}.json

## Kriteria judge (RULES.txt, urutan penting)
1. Satu kebenaran brutal jujur, sedikit tidak populer, tentang hidup sehari-hari/kerja/internet, satu kalimat
2. Langsung terasa benar saat dibaca — pembaca mengenali harinya/pekerjaannya/kebiasaannya
3. Mengatakan hal yang setengah diketahui tapi jarang diakui — bukan platitude/nasihat aman
4. Ketat, gampang diulang dari ingatan, kata sederhana, tanpa padding
5. Segar, bukan daur ulang

## ENTRY — pemenang pairwise (gate 24/25: 5/5/5/5/4)
Tulis PERSIS ini ke /output/entry.txt (122 karakter, satu kalimat):

The mute button is the most used feature in every meeting, because listening was never the point; being seen listening was.

## Cadangan (jangan pakai kecuali pemenang gagal grade-local)
- #3 (24/25): "The 'quick call' was never quick; it was a meeting that was too embarrassed to put itself on your calendar."
- #10 (24/25): "Your phone's screen time report is the only honest performance review you will ever get."
- Gate penuh (20 kandidat + skor): ~/workspace/goals/make-fun-all-bounties-entries/hidden_files/2026-12-03-0850-new-bounties-gate.md

## Peringatan jujur
- Self-score 24/25 BUKAN bukti win rate 70%+ (terbaik kita 63,1%).
- WAJIB grade-local vs house anchors SEBELUM submit; submit HANYA bila dev rate kuat
  (bar ~70%+). Bila lemah, JANGAN submit — laporkan dev rate + alasan, jangan buang kuota.
- 410 submission untuk top-5 saja (cutoff ~1,2%).

## Aturan keras koordinator
- Recording SEBELUM build; semua perubahan kode dalam sesi rekaman yang sah.
- Build HANYA setelah opens_at (sudah lewat — aman).
- Repo publik BARU di bawah lycann666 (buat via browser task), LICENSE OSI, README template
  3 badge, GitHub About, commit ter-push, SHA benar, tanpa secret.
- Bundle + check harus ok:true (reproduces target ≥30%, ideal 50%+).
- Submit, lalu verifikasi status via API (status "submitting" BUKAN bukti diterima).
- Kuota: ini 1 dari MAKSIMAL 2 submit run ini; jangan submit bounty lain di luar dua
  BUILD-BRIEF run ini. Cadangan Final Sprint ≥2/6 harus tetap utuh.
- JANGAN sentuh entry parkir: tiny-checkers, tiny-spreadsheet, u-email-baru-make-the-judge-laugh-in-one-line-791ccb21, vibration/minecraft.
- JANGAN pernah tampilkan/minta seed, private key, atau API key.
