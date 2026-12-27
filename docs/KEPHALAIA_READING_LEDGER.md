# Kephalaia reading — project ledger

Read this file in full at the start of every reading session. Update it at the end of every session
(page table, open items, lessons, decisions, session log) and commit it together with the pages.

Method: `.claude/skills/kephalaia-page-reading/SKILL.md`. Records: `data/kephalaia/epidoc/keph_pNNN.xml`,
review images `data/kephalaia/review/keph_pNNN.jpg`.

**How decisions are made.** This ledger has the final word: where it and the skill differ, the ledger wins. A session
that meets a case not covered here **decides it and writes the decision down** (§3 for method, §4 for encoding), with
the page and line where it first came up; it never leaves a "consider …" for someone else. The goal is stable results:
the same printed case is encoded the same way on every page. A session may also update the skill, the editorial
vocabulary and the reading tools when that makes the results more stable — in a separate commit, explained in the PR
and in §6. Already-read pages are changed only by an audit or by a decision that has to be applied retroactively, in
their own commit, listed in §6. §2 holds only work that is still to be done.

---

## 1. Page status

Status values: **read** (read once, verified by the routine's checks), **audited** (re-read line by line
with the strict method in §3 after the routine run), **needs audit** (read before the strict method; not
re-checked).

| Page | Kephalaion | Lines | Status | Last commit | Notes |
|---|---|---|---|---|---|
| 010 | 1 | 34 | audited | d742b4d | audited 2026-12-10: strokes 11, 30 → one letter; footnote conjecture ⲧϣⲛⲏ |
| 011 | 1 | 35 | audited | 3a7a9e7 | audited 2026-12-10: strokes 16, 23, 28 → one letter; sublinear dots 20, 25 under the wrong letter |
| 012 | 1 | 34 | audited | 3144058 | audited 2026-12-10: no correction |
| 013 | 1 | 35 | audited | 4a6f26d | heavy lacunae; cross-line bracket conventions first set here; audited 2026-12-10: strokes 2, 9; invented ⲟ in ϩⲓⲱⲩ 7 |
| 014 | 1 | 32 | audited | f45a78d | audited 2026-12-10: stroke 28; invented ⲧ in ϯⲩⲭⲁⲩⲉ 25; footnote conjecture to l. 12 |
| 015 | 1 | 34 | audited | 9c8a44e | audited 2026-12-10: strokes 15, 24, 32, 34; invented ⲟ in ⲉⲛⲁϣⲱⲩ 34 |
| 016 | 1 → 2 | 36 | audited | dcf95ea | kephalaion 2 opens l. 32, title ll. 33–34; audited 2026-12-10: seven strokes |
| 017 | 2 | 35 | audited | 0579021 | audited 2026-12-10: stroke 8; apostrophe in the dot run 13; dot under ⲩ of ⲟ̣ⲩ̣ⲛ 16 |
| 018 | 2 | 37 | audited | ea5025b | ~95 % lacuna; corrected 2026-11-14 (runs, dots, l.13 stroke, ll.19/21/22 letters) |
| 019 | 2 | 35 | audited | 67f95ca | corrected 2026-11-14 (runs, dots, all strokes, ll.1/29 letters) |
| 020 | 2 | 35 | audited | 86b2dfa | read + audited 2026-11-14; audit added ϣ̣ l.32 |
| 021 | 2 | 36 | audited | e1dc18a | ll.5–11 no text (zerstört / unlesbar); audit added ϣ̣ l.23 |
| 022 | 2 | 35 | audited | 86cea54 | ll.1–8 no text; audit added ϣ̣ ll.28, 31 |
| 023 | 2 → 3 | 33 | audited | 52793b2 | kephalaion 3 opens l. 14, title ll. 15–16; audit added ϣ̣ ll.20, 22, 24 |
| 024 | 3 | 33 | audited | 8c518f2 | running title ⲙⲡⲥⲁϩ (apparatus); audit: no reading changes |
| 025 | 3 → 4 | 36 | read | aa56f9c | kephalaion 4 opens l. 7, title ll. 8–10; footnote correction ⟨ⲛ⟩ l. 26; l. 4 stroke corrected after pixel measure |
| 026 | 4 | 34 | read | 9cba172 | dotted ϣ ll. 3, 5; bare `[` l. 7; two `rejected` footnotes |
| 027 | 4 | 31 | read | d44719e | ll. 21–23 all dots; printed apostrophe after ⲧ l. 1 kept only in a note |
| 028 | 4 → 5 | 36 | read | c2f0e39 | kephalaion 5 opens l. 1, title ll. 2–3; l. 24 "vollständig zerstört" (see §2); correction ⟨ϭ⟩ l. 29 |
| 029 | 5 | 35 | read | 7609e62 | footnote "12" belongs to l. 13; "Kaum" footnote encoded as conjecture (see §2); \ⲡⲓⲑⲩ/ l. 30 |
| 030 | 5 → 6 | 36 | read | a15d578 | kephalaion 6 opens l. 12, title ll. 13–16; correction ⟨ⲙ⟩ l. 2; colon after ⲛⲁⲛⲏϩⲉ l. 11 in a note only |
| 031 | 6 | 33 | read | 993ad88 | dotted ϣ l. 8; «ⲡⲉⲓϣ» sic l. 7 ("unbekannt"); correction ⟨ⲡ⟩ l. 8 |
| 032 | 6 | 34 | read | 06bd1ea | bare `[` l. 23; «ϭⲓⲣⲁϥ ϭⲓⲣⲉ» sic l. 22; no dotted ϣ |
| 033 | 6 | 35 | read | 116d554 | dotted ϣ l. 23; deletion point over ⲧ l. 12 → ⟦ⲧ⟧; corrections ⟨ⲛ⟩ ll. 15, 27; l. 20 ⲉⲧϫⲏϥ corrected 2026-11-15 |
| 034 | 6 → 7 | 33 | read | 9ca08cb | kephalaion 7 opens l. 13, title ll. 14–15; "korrigiert; gemeint ist" l. 8 (see §2); point after ϣⲁⲁⲛⲏϩⲉ l. 12 in a note only |
| 035 | 7 | 34 | read | b12393c | nomen-sacrum overline printed over ⲡⲉ, not ⲓⲏⲥ (l. 13); unclosed `[` + dots + extant text l. 31 |
| 036 | 7 → 8 | 35 | read | b12393c | kephalaion 8 opens l. 27, title ll. 28–29; colon end of kephalaion 7 l. 26 (note only) |
| 037 | 8 → 9 | 36 | read | b12393c | kephalaion 9 opens l. 28, title ll. 29–30; correction ⟨ⲉ⟩ l. 17; 26 ⲉϥⲛⲁⲱⲡ fixed before commit (join) |
| 038 | 9 | 33 | read | 32b37be | \ⲛⲉ/ l. 9; correction ⟨ⲟⲩ⟩ l. 1; conjecture l. 32; ⲧⲙⲡⲥⲁⲙⲡⲓⲧⲛⲉ one word l. 32 |
| 039 | 9 | 34 | read | f2755ae | dotted ϣ ll. 26, 31; free-standing cross l. 19 (note only); «ⲁⲡⲛⲗⲁϩ» sic l. 5; ⟨ⲛ⟩ l. 7, ⟨ⲛⲏ⟩ l. 18; queried correction l. 24 |
| 040 | 9 | 34 | read | fdb64cd | middle dot l. 26; correction ⟨ⲙ⟩ l. 13; no dotted ϣ |
| 041 | 9 | 34 | read | 6a8b999 | dotted ϣ l. 13; \ⲛ/ l. 19, ⲛ\ⲉ/ l. 28; split bracket "[ blank ϣⲱ]" l. 31 |
| 042 | 9 → 10 | 35 | read | 67e8a8e | kephalaion 10 opens l. 24, title ll. 25–26; dotted ϣ l. 29; «ⲙⲙϣⲙϣⲉⲧⲉ» sic l. 4; stroke over ⲙⲛ covering neither by half l. 1 |
| 043 | 10 → 11 | 35 | read | 12d1ea7 | kephalaion 11 opens l. 22, title ll. 23–24; dotted ϣ l. 2; ⟨ⲡ⟩ l. 5, ⟨ⲓ⟩ l. 24; blank inside one restoration l. 34 |
| 044 | 11 → 12 | 35 | read | 529cb7e | kephalaion 12 opens l. 19, title ll. 20–22; l. 31 "unlesbar (abgerieben)" (new id); «ⲡⲁⲣⲁⲡⲉϩⲟⲩⲧ» sic l. 21; ⟨ⲉ⟩ l. 16 |
| 045 | 12 → 13 | 33 | read | d8dae6f | kephalaion 13 opens l. 16, title ll. 17–18; ll. 20–24 "bis auf geringe Spuren zerstört" (new id); unpaired `]` ll. 9, 10, 13; rejected footnote l. 28 |
| 046 | 13 → 14 | 33 | read | c35d7c0 | kephalaion 14 opens l. 13, title ll. 14–15; ll. 21–24 "bis auf ganz geringe Spuren zerstört" (new id); dotted ϣ l. 16; very faint dots ll. 1–12 |
| 047 | 14 → 15 | 35 | read | e1d2c42 | kephalaion 15 opens l. 22, title ll. 23–25; l. 6 "nur geringe Spuren"; ll. 34–35 "nicht gelesen"; stroke touching ⲃ l. 31 |
| 048 | 15 | 35 | read | 7e6a64b | \ⲡⲙⲟⲩ/ l. 20 (footnote "über der Zeile"); l. 30 "unlesbar" + unpaired `]`; ll. 11, 22, 23 dots below the ink threshold |
| 049 | 15 → 16 | 35 | audited | dc77240 | pilot page; audited 2026-12-10: no correction |
| 050 | 16 | 33 | read | 2b06aa0 | correction ⟨ⲓ⟩ l. 25; dotted ϣ l. 25; two ⲡⲛⲁ bars beginning on the second ⲡ (ll. 23, 26) |
| 051 | 16 | 33 | read | 58b6428 | dittography over ll. 30–31 (split per line); "auf Rasur" l. 10, "klein" l. 14 (new ids); ⟨ⲙ⟩ l. 26; dotted ϣ l. 9 |
| 052 | 16 | 34 | read | e81b90d | middle dots ll. 12, 19; apostrophe l. 20; \ⲁⲃⲁⲗ/ l. 16 ("oberhalb der Zeile"); dotted ϣ l. 12 |
| 053 | 16 | 32 | read | aa81b5b | \ϥ/ l. 5; "von …, vielleicht" l. 21; "ganz unsicher" l. 24; dotted ϣ ll. 8, 29 |
| 054 | 16 | 32 | read | 7e481da | raised mark after ϩ l. 10 → apostrophe; two bars over ⲙⲛⲛ l. 20; ⟨ⲛ⟩ l. 25; ⲯ l. 14; dotted ϣ l. 27 |
| 055 | 16 → 17 | 34 | read | 1f9e96f | kephalaion 17 opens l. 16, title ll. 17–18; pale print (strokes at grey < 170); enlarged dotted ⲡ l. 19; l. 34 all dots |
| 056 | 17 | 34 | read | 476cd88 | dotted ϣ l. 5 (found by reconcile); "abgerieben" l. 10; enlarged ⲡ̣ l. 7, ⲧ̣ l. 30; ⲛϩ ⲙⲛ l. 23 ⲙ 48 % |
| 057 | 17 | 32 | read | 8fd621d | dotted ϣ l. 25; ⟨ⲥ⟩ l. 3, ⟨ⲡⲁ⟩ l. 22; unnumbered footnote assigned to l. 11 by content; "[ blank ϣⲁⲙ]ⲧ" l. 32 |
| 058 | 17 → 18 | 33 | read | cc84f9c | kephalaion 18 opens l. 1, title ll. 2–3; footnotes numbered one line low (printed=N); new sign high-point l. 29; "fraglich" l. 23; dotted ϣ ll. 2, 5, 7, 30 |
| 059 | 18 | 33 | read | 20a40a3 | l. 1 all dots (not in `bands`); ⟨ⲡⲁ⟩ l. 3, ϣⲟⲩϣⲟ⟨ⲩ⟩ l. 9; orphan ] after ⲧ l. 25; no dotted ϣ |
| 060 | 18 → 19 | 32 | read | a1d97a1 | kephalaion 19 opens l. 13, title ll. 14–15; ll. 2–12 left half lost (orphan ]); \ϩ/ l. 27; "oder" footnote assigned to l. 30 |
| 061 | 19 | 31 | read | 56311b3 | ll. 1, 12 all dots; nomen-sacrum bars over ⲏⲥ only (ll. 17, 27); ⟨ⲡ⟩ l. 23; middot l. 20; no dotted ϣ |
| 062 | 19 | 33 | read | 99361c8 | pale page, left half abraded (footnote → `app.page-condition`); new sign loop-mark l. 27; ll. 29–33 "geringe Spuren"; dotted ϣ ll. 23, 26 |
| 063 | 19 → 20 | 35 | read | d78fbde | kephalaion 20 opens l. 19, title ll. 20–21; dotted ϣ l. 17; middot l. 25; ll. 1–18 heavy lacunae |
| 064 | 20 → 21 | 35 | read | 9975070 | end mark `:—` mid-kephalaion l. 1; kephalaion 21 opens l. 13, title ll. 14–16; "[ wohl leer ]" l. 32 (new id); ⟨ⲟⲩ⟩ l. 21; "wie im Boh." l. 22 |
| 065 | 21 → 22 | 33 | read | ba24deb | kephalaion 22 opens l. 14, title ll. 15–16; ll. 19–20, 24, 32–33 statements; ⟨ⲱ⟩ l. 18; l. 31 run corrected after reconcile |
| 066 | 22 → 23 | 36 | read | d0cda57 | kephalaion 23 opens l. 28, title ll. 29–30; ll. 20–21 "fast ganz zerstört"; arched stroke over ϥ l. 8; no dotted ϣ |
| 067 | 23 | 34 | read | 27455f0 | dotted ϣ ll. 5, 29; unmarked blanks ll. 18 (76 px), 20 (41 px); enlarged Ⲁ restored in brackets l. 23; orphan ] l. 27 |
| 068 | 23 | 33 | read | f9148cd | ll. 1–15 left part lost (orphan ]); block in a dot row l. 4; double ] l. 6; "Qual. zu" (new id `app.grammar`) l. 25; conjecture l. 26 |
| 069 | 23 | 33 | read | 13eb446 | dotted ϣ l. 17; ⟨ⲧⲉ⟩ l. 14; [ⲛⲁϭ?] l. 14; 29 ⲛⲉⲙⲉⲩ fixed before commit (join) |
| 070 | 23 → 24 | 33 | read | ce51577 | kephalaion 24 opens l. 8 (numeral), l. 9 blank, title ll. 10–11; dotted ϣ l. 28; ⟨ⲱⲅ⟩ l. 29; oblique stroke on ⲗ ll. 19, 24, 26; enlarged Ⲛ at line end l. 14 |
| 071 | 24 | 33 | read | afb6169 | ⟨ⲛ⟩ l. 16; \ⲙ/ l. 30 ("üb. d. Zeile"); enlarged Ⲛ̄ at a line end after % l. 14; middot l. 9; "[ⲟⲩⲱϣⲉ ?ⲟⲩⲁ]" split l. 21; no dotted ϣ |
| 072 | 24 | 35 | read | cdac82b | ll. 9–17 heavy lacunae; ⟨ϩ⟩ + "Qual. von" l. 29; two separate bars over ⲣⲣ l. 14; ‡ ll. 2, 3, 23; no dotted ϣ |
| 073 | 24 | 33 | read | edad638 | block ▪ at a line start l. 3; ll. 12–13 all dots; "Lies" removing printed letters ll. 18, 29 (text as printed); dotted ϣ l. 22; 24 ⲥⲉϩⲱⲩ fixed before commit (preview) |
| 074 | 24 | 33 | read | 24a871f | dotted ϣ l. 3; ⟨ⲥ⟩ l. 20; "ganz unsicher" l. 32; [ⲉ(ⲉ)ϥ] l. 27; 29 a dot under ⲣ removed before commit (reconcile) |
| 075 | 24 | 34 | read | 61f0b1c | "Über dem ⲉ noch ein ⲛ" l. 9 (text unchanged); block ▪ in a dot row l. 8; dotted ϣ ll. 29, 30; five sections opening with enlarged Ⲡ (ll. 13, 16, 20, 24, 32) |
| 076 | 24 → 25 → 26 | 36 | read | b203328 | kephalaion 25 opens l. 15, title ll. 16–17 "Überschrift ganz verwischt" (new id); kephalaion 26 opens l. 26, title ll. 27–28; apostrophe inside a dot run l. 9; «ϯⲙⲏⲧⲉ» sic l. 9; no dotted ϣ |
| 077 | 26 → 27 | 34 | read | c2fcccc | kephalaion 27 opens l. 22, title ll. 23–24; dotted ϣ l. 21; small middle dot l. 31; correction removing ⲛ l. 9 (text as printed) |
| 078 | 27 | 34 | read | 9ab495d | dotted ϣ l. 3; ⟨ⲛ⟩ l. 15; oblique stroke over ⲡ l. 33; "oder … zu erg." l. 4; correction removing ⲡ l. 21 |
| 079 | 27 → 28 | 35 | read | 9f20aca | kephalaion 28 opens l. 13, title ll. 14–15; dotted ϣ ll. 8, 19, 23, 28 (two); "(?)" after a word l. 1; no footnotes |
| 080 | 28 | 36 | read | 8dfdbc5 | l. 13 all dots (not in `bands`); dotted enlarged Ⲡ ll. 5, 25; two bars over ⲛⲓⲏⲥ l. 22; ⟨ⲛ⟩ l. 18; ⲡⲁⲏⲣ l. 30 fixed before commit (strip join); dotted ϣ l. 10 |
| 081 | 28 → 29 | 33 | read | aaa03d8 | kephalaion 29 opens l. 21, title ll. 22–23; "Lies … oder …" l. 24 (conjecture, new variant); oblique stroke over ϥ l. 15; no dotted ϣ |
| 082 | 29 | 34 | read | 297d0c0 | the nine thrones; orphan ] l. 13; oblique tick over ⲁ l. 12; two bars over ⲛⲓⲏⲥ l. 33; "zwischen den Zeilen" l. 25 (added-above, new variant); no dotted ϣ |
| 083 | 29 → 30 | 33 | read | 826570e | kephalaion 30 opens l. 17, title l. 18; unmarked blanks ll. 1, 4, 8; block ▪ l. 5; ⟨app⟩ "Lies ⲛ̄ⲣⲣⲟ" l. 3 (text as printed); dotted ϣ l. 28 |
| 084 | 30 → 31 | 34 | read | 8ff9aed | kephalaion 31 opens l. 5, title ll. 6–8; \ⲟⲩ/ l. 4; double opening bracket l. 17; enlarged Ⲛ̄ at the line end l. 9; ⲯ (not ϯ) in ⲧⲯⲩⲭⲏ; no dotted ϣ |
| 085 | 31 → 32 | 35 | read | 371acbf | kephalaion 32 opens l. 19, title ll. 20–21; ⟨ⲩ⟩ l. 17; \ⲡ/ l. 8; l. 35 a turned-over word (ⲙ̄ⲡⲣⲓⲉ); dotted ϣ ll. 16, 22, 33 |
| 086 | 32 → 33 → 34 | 35 | read | ccdff96 | kephalaion 33 opens l. 18, title ll. 19–21; 34 opens l. 31, title ll. 32–33; ⟨ⲛ⟩ l. 12, ⟨ⲡ⟩ l. 32; oblique stroke on ϥ l. 7; l. 2 ⲙⲛ stroke fixed before commit (preview); no dotted ϣ |
| 087 | 34 → 35 → 36 | 35 | read | 5861df0 | kephalaion 35 opens l. 14, title ll. 15–16; 36 opens l. 30, title ll. 31–32 (margin numerals on l. 31, corrected after review); "Am Rande … nicht lesbar" l. 4 (new id `margin-addition`); orphan ] l. 23; no dotted ϣ |
| 088 | 36 | 34 | read | b62d977 | l. 34 a lone numeral ⲗⲋ inside kephalaion 36 (number line, no milestone); block ▪ at the line end l. 21; dotted ϣ l. 9; page number ⲡ̣ⲏ̣ |
| 089 | 36 → 37 → 38 | 36 | read | 896c261 | kephalaion 37 opens l. 1 (numeral below the running title; "Die Zahl steht über", new id `number-position`), title l. 2; 38 opens l. 18, title ll. 19–20; "Lies ⲧϣⲁⲣⲡ" l. 5 (text as printed); dotted ϣ l. 23 ("ganz unsicher") |
| 090 | 38 | 33 | read | c761219 | \ⲱ/ l. 3; apostrophe l. 4; added-above words l. 17; conjecture/dittography l. 27; bare `[` ll. 15, 30; 4 ⲉⲕⲁϫⲟⲟⲥ fixed before commit (preview); no dotted ϣ |
| 091 | 38 | 33 | read | a94d22e | "Rechte Hälfte der Seite stark abgerieben" (page-condition, l. 1); dotted ϣ l. 4; mid-line "leer" l. 19; "Lies ⲛⲁⲧⲛ̄ⲕⲁⲧⲉ" l. 19 (text as printed); ⲧⲁⲡⲧⲏⲩ l. 28 (broken ⲡ leg, not ⲓ) |
| 092 | 38 | 33 | read | be1a00e | \ⲛ/ l. 2 ("übergeschrieben"); ⟦ⲛ⟧ l. 5 ("durch Punkt oben getilgt"); dotted ϣ l. 25; ϭⲱⲱ̣ⲛⲧ l. 27 (not ϣ, 8×); 14 ⲉϥⲁⲟⲩⲱⲥϥ fixed before commit (preview) |
| 093 | 38 | 34 | read | 497fafc | dotted ϣ ll. 10, 24; \ⲁ/ l. 33; enlarged Ⲡ mid-line l. 10; block ▪ at the line end l. 30; ⲓⲏⲥ bar over ⲏⲥ only l. 31 |
| 094 | 38 | 33 | read | 136ae03 | ⟨ⲟⲩ⟩ l. 3; "Ende ursprünglich" l. 10 (new id `app.original-reading`); «ⲛ̄ⲛ̣ⲉⲩ» sic l. 12 ("statt"); oblique tick over ⲕ l. 18; orphan ] l. 15; no dotted ϣ |
| 095 | 38 | 32 | read | ee96e6e | [ⲣⲁ(?)] split l. 14; two "[ blank ]" lines 31–32; "(?)" after ϣⲁⲩⲣ̄ϭⲁϫⲏ l. 32 (footnote "sehr unsicher"); smudged line-end ⲛ l. 23 fixed before commit (preview); no dotted ϣ |
| 096 | 38 | 33 | read | 94c7b88 | dotted ϣ l. 17; \ⲩ/ l. 5; ⲛ̄ϥ bars over the join measured on every line (both ≥ 50 % except 27); middot l. 25; correction "Lies ϣⲁϥϫⲡⲟ" l. 28 (text as printed) |
| 097 | 38 | 34 | read | 8cea4d5 | "Es müßte lauten" l. 2 (conjecture, `ec6ed70`); dotted ϣ ll. 6, 10, 26; orphan ] ll. 6, 30; oblique stroke on ϫ l. 29; mid-line "leer" l. 19; scan blemish between ll. 26/27 |
| 098 | 38 | 31 | read | 4abeaf1 | "Über ⲁⲃⲁⲗ etwas übergeschrieben" l. 8 (`82f0548`); ⟨ⲛ⟩ l. 2; block ▪ at the line start l. 23; bare `[` l. 11; oblique stroke on ϫ l. 18; no dotted ϣ |
| 099 | 38 | 33 | read | 0cfcb00 | ⟨ⲛ⟩ l. 2; "Lies ϣⲁⲣⲉ statt ϣⲁⲧⲉ" l. 9 (text as printed); ⲍ in ⲧⲍⲱⲛⲏ ll. 19, 23, 30; dotted ϣ ll. 10, 12; four sections after unmarked blanks with enlarged Ⲉ/Ⲧ |
| 100 | 38 | 33 | read | 29d478c | \ⲱ/ l. 18, \ⲛ/ l. 25 (footnote lemma with one ⲛ); [ⲃⲁ(?)] l. 25; separate bars over ⲃ ll. 26, 27, 31, 33; ϯ in ekthesis not enlarged l. 23; ⲙⲡⲟⲩⲑⲃⲓⲟ (no ⲧ, 6×) l. 31; no dotted ϣ |
| 101 | 38 | 34 | read | e6bc94f | grey blocks where the sense calls for ⲉ ll. 9 (line start), 30 (line end), pixel rows show no letter; ⟨ⲛ⟩ l. 18, ⟨ⲟⲩ⟩ l. 31; lone ϯ between words l. 21; dotted ϣ l. 17 |
| 102 | 38 → 39 | 36 | read | e6bc94f | kephalaion 38 ends l. 12 with `:—`; 39 opens l. 13, title ll. 14–15 (margin ⲗ̣[ⲑ]); "leer" inside a restoration l. 36 (`blank-probable`, `47e11e0`); unnumbered "— Lies ⲟⲩⲟⲩⲁⲣⲡ (Crum)" assigned to l. 25; dotted ϣ l. 16 |
| 103 | 39 | 33 | read | f1d5e52 | thick raised line-end stroke over ⲱ l. 3; smudged line-end ⲛ l. 18 (pixel rows); colon + "leer" at a section end l. 33; "Lies ⲛ̄ⲁⲓⲱⲛ" l. 21 (text as printed); dotted ϣ l. 24 |
| 104 | 39 → 40 | 35 | read | 4163fc1 | kephalaion 40 opens l. 21, title ll. 22–23 (left margin [ⲙ̄]); \ⲡⲉ ⲡⲙⲟⲩ/ l. 6; "ⲛ̄ϥ kleiner geschrieben" l. 3 (`60d3310`); ϩ̣̀ dot joined to the tail l. 10; square dot in a dot row l. 35; dotted ϣ l. 8 |
| 105 | 40 → 41 | 35 | read | c7755b1 | kephalaion 41 opens l. 15, title ll. 16–17; thick interline bar read as a stroke over ⲥⲗ l. 6; open ⲟ (reversed-ⲥ shape) in ⲩⲡⲟⲡⲟⲇⲓⲟⲛ l. 9; "in Ligatur" l. 4 (new id `app.ligature`, `7b147ed`); ⲛⲟ\ⲩ/ⲣⲏϩ l. 11; no dotted ϣ |
| 106 | 41 → 42 | 35 | read | 6c73c58 | kephalaion 41 ends l. 20 (ϣⲁ ⲁⲛⲏϩⲉ, no "leer", no sign); 42 opens l. 21, title ll. 22–23; "Statt ⲧϭⲓⲛⲃⲱⲗ lies ϭⲓⲛⲃⲱⲗ" l. 2 (text as printed); \ⲛ/ l. 30; 18-dot run l. 34; no dotted ϣ |
| 107 | 42 | 35 | read | 440cdbe | dotted ϣ ll. 2, 12; "ϫⲓ ⲟⲩⲁⲓ̈ϣ, lies ϫⲓ ⲟⲩⲁⲓ̈; ϣ ist wahrscheinlich Rest von ϣⲁ" l. 4 (two rows, `e5dbcb5`); \ⲛ/ l. 35; bars over ⲃ ll. 23, 29, 32; oblique tick on ⲗ l. 14 |
| 108 | 42 | 36 | read | c1ec683 | ⟨ⲛ⟩ l. 4; \ϣ/ l. 5; block ▪ inside a restoration l. 8 (spaced as 68.4, fixed in `c1ec683`); dotted ϣ l. 6; ⲯ ll. 2, 4; ll. 33–36 heavy dot runs |
| 109 | 42 | 36 | read | 0f76155 | no footnotes; dotted ϣ l. 26; ⲡⲧⲗ̀ⲧⲗ̀ with oblique strokes on ⲗ ll. 14, 24; ll. 17–20, 34–36 heavy lacunae; [Ⲡⲁⲗⲓⲛ] in ekthesis l. 30 |
| 110 | 42 | 36 | read | 9ac15a3 | the "fathers" sections Ⲡⲙⲁϩⲥⲛⲉⲩ … Ⲡⲙⲁϩⲙⲛⲧⲟⲩⲉ (ll. 8–35); l. 17 all dots (no band); block ▪ l. 14; "[ leer" l. 34 → blank-probable; \ⲏⲕ/ l. 21; ⲯ l. 29; no dotted ϣ |
| 111 | 42 → 43 | 35 | read | 604ef3b | pilot page re-read with the strict method (2026-12-01); kephalaion 43 opens l. 18, title l. 19; {ⲧⲉ} + «ϫⲱⲩ» l. 9; seven ⲱⲟⲩ/ⲱ/ⲓ errors of the first draft caught on the glyph columns (§3.47); dotted ϣ l. 28 |
| 112 | 43 | 36 | read | 2799fad | \ⲛ/ l. 16; "Ableitung von ⲉⲓⲱⲣϩ?" l. 8 (`app.grammar`, `1c3523e`); "abgerieben" l. 17; high-point l. 33; ⲯ in ⲡⲗⲓⲯⲁⲛⲟⲛ l. 13; dotted ϣ l. 34 |
| 113 | 43 → 44 | 37 | read | 70a1239 | kephalaion 44 opens l. 26, title ll. 27–28 (no ornaments); \ⲃⲟ/ l. 4; ⟨ⲩⲉ⟩ ll. 3, 33, ⟨ⲛ⟩ l. 37; "Am Rande noch zu lesen" l. 32 (`margin-addition`, `34e8196`); ns-bar over [ⲡ]ⲛⲁ l. 30; no dotted ϣ |
| 114 | 44 | 33 | read | 238fc16 | block ▪ at the line start l. 5; ⟨ⲟⲩⲛ⟩ l. 20 ("Lies anstatt"); enlarged Ⲛ̄ mid-line l. 3; ⲛϥ bars measured ll. 31; no dotted ϣ |
| 115 | 44 | 31 | read | 447b642 | ⟨ϥ̄⟩ l. 1; apostrophe after ⲟ l. 11; ⲝ (not ⲍ) l. 18; l. 22 ⲉⲣⲱⲩ corrected after commit (§3.47); no dotted ϣ |
| 116 | 44 → 45 | 35 | read | 08d800e | kephalaion 45 opens l. 1, title l. 2; dittography {ϩ̄ⲛ̄ ⲧⲁⲣⲭⲟⲛⲧⲓⲕⲏ} l. 27; orphan ] after ϩ l. 13; "abgerieben" l. 17; ⲝ l. 26; oblique tick on ϣ l. 33; no dotted ϣ |
| 117 | 45 → 46 | 34 | read | ddc9756 | kephalaion 46 opens l. 10, title l. 11; «ⲛ̄ⲥⲉⲓ̈» sic l. 2; Sogdian parallel footnote ll. 5–9 (`parallel`); ⟨ⲛ̄⟩ l. 15, ⟨ⲁⲧ⟩ l. 22; three bars over ⲛϥⲣⲣⲣⲟ l. 22; no dotted ϣ |
| 118 | 46 → 47 | 34 | read | 2a30834 | kephalaion 47 opens l. 13, title ll. 14–15; ⟨ⲧ⟩ l. 2; {ⲙ̄ⲡⲁⲓⲱⲛ} l. 9; \ⲛ/, \ⲉ/ l. 30; block ▪ at the line start l. 23; faint dot under ⲡ l. 16 (§3.48); no dotted ϣ |
| 119 | 47 | 32 | read | 4083888 | dotted ϣ l. 15; ⟨ⲛ⟩ l. 29; "vgl. 109, 11" l. 13 (`parallel`); ⲡⲡ̄ⲛ̄ⲁ̄ bar from the second ⲡ l. 12; middot l. 31 added after commit (§3.48) |
| 120 | 47 → 48 | 33 | read | f3b065f | kephalaion 47 ends l. 20 with `:—`; 48 opens l. 21, title l. 22; "leer?" l. 31 (new id `blank-query`); ⟨ⲙⲟⲥ⟩ l. 31 (ⲛⲕⲟⲥ ⲙⲉⲛ, caught before compile, §3.47); ⲯ l. 32; bar over ⲃ l. 28; dotted ϣ l. 17 |
| 121 | 48 | 35 | read | e47794c | block ▪ at the line start l. 31; "plur. von" l. 4 and "in die beiden Bestandteile … zerlegt" + "vgl." l. 33 (`grammar`, `parallel`); oblique stroke over ⲗ l. 25; ⲛⲟⲩⲡⲧⲱⲙⲁ l. 2 and ⲉⲧϣⲗⲏ l. 21 corrected after commit (§3.49); no dotted ϣ |
| 122 | 48 | 32 | read | 3b6d75d | "Besser ϩⲛ̄ ⟨ⲛ⟩ⲟⲩⲗⲓϩⲙⲉ" l. 11 (`conjecture`, `15213f4`); ⲡⲡ̅ⲛ̅ⲁ̅ bar from the second ⲡ l. 19; two ϯ in ϯϯⲉ l. 7 (8×); oblique ticks on ⲕ l. 11 and ϥ l. 13; thick raised bar over ⲏ l. 13; unmarked blank of 72 px before an enlarged Ⲧ l. 31; no dotted ϣ |
| 123 | 48 | 32 | read | 532fdbe | dotted ϣ twice l. 22; ⲣ̣ with the dot at the foot of the descender l. 12; ⲯ ll. 12, 27; ⟨ⲛ⟩ l. 2; "Lies" removing a letter l. 1 and transposing ϩⲃ l. 25 (text as printed); ⲡⲛϫⲁⲓⲥ without a bar ll. 16, 25 |
| 124 | 48 | 32 | read | 2902348 | pale page (strokes at grey < 150–165, dots counted on the 4× strips); "Das Ende von Zeile 2 nicht beschrieben" (new id `app.not-written`, `9a9a1fe`); l. 32 thirty pale dots, missing from `bands`, found on the preview (§3.49); ⲛⲡⲥⲁ l. 17 (not ⲛⲧⲡⲥⲁ, 10×); no dotted ϣ |
| 125 | 48 → 49 → 50 | 35 | read | 3202422 | kephalaion 49 opens l. 1 (numeral), title l. 2; 50 opens l. 25 (numeral), title ll. 26–27 (margin ⲛ̄ between the title lines → l. 26); pale middle dot l. 9 (grey 162, §3.48); ⟨ⲩⲉ⟩ l. 12, ⟨ⲛ⟩ l. 21 (word division kept); ⲡⲛ̄ϫⲁⲓ̈ⲥ bar over ⲛ only ll. 3, 33; no dotted ϣ |
| 126 | 50 → 51 | 33 | read | a252a0f | kephalaion 51 opens l. 30 (numeral), title l. 31 (ornaments, margin numerals on the title line); "ⲉ in ⲉⲙⲛ über der Zeile" → \ⲉ/ l. 9, "Lies ⲁϯϣⲓ ⲁⲣⲁⲩ" (transposition, text as printed); raised line-end bar over ⲟ of ⲛⲕⲉⲡⲣⲟⲥⲱⲡⲟ l. 10; ⲛⲛ bar centred on the join l. 4 (§3.17); ⲯ l. 22; no dotted ϣ |
| 127 | 51 → 52 | 32 | read | 3ef2cf5 | kephalaion 52 opens l. 24 ([ⲛ]ⲃ̄, bar over the bracket), title l. 25; "oberhalb von ϥ wahrscheinlich ⲩ" + "Lies ⲙ̄ⲡϥⲧⲁⲩ" l. 7 (`10f0ea7`); bars over ⲃ joined to its top by one row ll. 1, 6, 19, 21; square Ε read as ⲉ l. 14; apostrophe l. 17; ll. 30–32 heavy dot runs; no dotted ϣ |
| 128 | 52 | 31 | read | c9ba179 | ll. 28–31 braced "abgerieben" (`abraded` on each line); ⟨ϥ⟩ l. 4; "Lies ϩⲱⲟⲩ ⲁⲛ vgl. 144, 27" l. 8 (correction + parallel); "Vgl. … 148, 30" l. 14; enlarged Ⲕ in ekthesis l. 18; no dotted ϣ |
| 129 | 52 → 53 | 31 | read | 0aca30d | kephalaion 52 ends l. 4 with `:—`; 53 opens l. 5, title l. 6; "Nicht ⲃⲱⲗ" numbered 18 assigned to l. 19; "Das zweite ⲧ in ⲧⲛⲧⲁⲛⲧ über der Zeile" l. 27 (`1cebda2`); point sign before ⲟⲩⲛⲧⲉ l. 29; ⲡⲡⲛⲁ bar over a restored ⲡ l. 14; dotted ϣ l. 8 |
| 130 | 53 | 30 | read | ba014e8 | no footnotes; ⲯ ll. 25, 27 (7×); ll. 29–30 runs of 24 and 20 pale dots (dilated finder, §3.27); ϩ̣ l. 12; dotted ϣ l. 5 |
| 131 | 53 → 54 | 31 | read | 34f0015 | kephalaion 53 ends l. 9 ("leer"); 54 opens l. 10 (numeral ⲛ̣̄ⲇ̣̄), title l. 11 (left margin [ⲛ̄ⲇ̄]); "Lies ϩⲱⲃ ⲛⲓⲙ — Lies ⲉⲧⲙⲙⲉⲩ" l. 3 (two rows); three ⲡⲡ̄ⲛ̄ⲁ̄ bars from the second ⲡ (ll. 14, 18, 27); bar over ⲃ l. 20; dotted ϣ l. 12 |
| 132 | 54 | 31 | read | b517ccd | «ⲉⲣϣⲁ» sic + "vgl. 98, 2; 99, 2" l. 4; block ▪ at the line start l. 15; [Ⲡ]ⲁⲗⲓ[ⲛ] in ekthesis l. 6; many ⲛϥ bars measured (ll. 2, 3, 4, 13, 14, 16, 17); dotted ϣ l. 1 |
| 133 | 54 → 55 | 31 | read | 2e32fde | kephalaion 54 ends l. 3 (no "leer", no sign); 55 opens l. 4, title ll. 5–6 with "leer" inside; margin numerals' bars first taken for dashes (§3.51); ⲝ̀ l. 10; bar over [ⲛ]ϥ in the interline l. 27; no footnotes; no dotted ϣ |
| 134 | 55 | 30 | read | 34a3fcf | "Lies ⲁϫⲱⲟⲩ" l. 1 (text as printed); «ⲛ̄ⲥⲓ̈» sic l. 29; enlarged Ⲙ̄ in ekthesis l. 12; pale Ε read as ⲉ l. 8 (127.14); dotted running title ⲛ̣̄ⲕ̣ⲉ̣ⲫ̣ⲁ̣ⲗ̣ⲁ̣ⲓ̣[ⲟⲛ]; no dotted ϣ |
| 135 | 55 | 31 | read | 15a0a5c | "Lies ϩⲛ ⲟⲩⲟⲩⲱⲛϩ" l. 16 (⟨ⲟⲩ⟩); "ϫⲉ zu streichen" l. 19 (new variant, `a896365`); [Ⲙ̄ⲙ̄]ⲉ under one bar l. 27; unmarked blanks ll. 21, 24, 29; dotted ϣ l. 26 |
| 136 | 55 | 32 | read | a132e76 | ll. 23, 27 numbered list Ⲡⲟⲩⲉ / Ⲡⲙⲁϩⲥⲛⲉⲩ ⲙ̄ⲡⲗⲁⲥⲙⲁ; enlarged Ⲙ̄ after "leer" l. 20; \ϩ/ l. 15; pale speck at mid-height l. 18 not encoded (§4); no dotted ϣ |
| 137 | 55 → 56 | 32 | read | dfe3e1c | kephalaion 55 ends l. 11 (no "leer", no sign); 56 opens l. 12, title l. 13 (margin [ⲛ̄ⲋ̄] / ⲛ̄ⲋ̄); bar over ⲃ l. 2; ⟨ⲡ⟩ l. 25; "Lies ⲡⲗⲁⲥⲙⲁ" l. 5 (text as printed); no dotted ϣ |
| 138 | 56 | 32 | read | 885e93b | ⲙ̄ⲡⲛⲁⲃⲉ l. 18 and ⲙ̄ⲡⲉⲧⲁⲩϫⲓⲧϥ l. 28 first drafted with ⲡⲡ (§3.52); footnote block "▪ in ⲉⲛⲑⲩⲙⲏⲥⲓⲥ über der Zeile" l. 30 (§4); restored enlarged [Ⲥⲁⲡ] at the line end l. 26; dotted ϣ l. 29 |
| 139 | 56 | 31 | read | 4787bdf | no footnotes; lone ϯ at the line start l. 14; enlarged Ⲥ in mid-line ll. 16, 28; two bars over ⲛⲛ (ⲙ bare) ll. 1, 19; l. 9 run of 5 first counted 4 (§3.23); dotted ϣ l. 24 |
| 140 | 56 | 32 | read | 4d38dcf | ll. 30–32 braced "unlesbar"; "Zu … vgl. Till, Achmim. Gram." l. 21 (`grammar`, `71c7001`); \ϭ/ l. 8 (footnote "7"), \ⲣⲉ/ l. 22, \ⲟⲩ/ l. 25; curved stroke over ⲥ l. 8; no dotted ϣ |
| 141 | 56 | 31 | read | 1d77338f | no footnotes; ⲡⲓⲥⲙⲁⲧ printed twice l. 10; pale dot accepted l. 15 (grey 116, area 3); a lone dot read as one illegible letter l. 18; dot runs counted as dot-pitch spaces ll. 12, 13, 27–30; dotted ϣ l. 30 (dot displaced by the tail) |
| 142 | 56 | 31 | read | 118c6934 | "Lies" l. 17 (⟨ϥ⟩) and l. 24 (text as printed); \ⲛⲏ/ l. 31; a ϯ 22–23 px wide inside ϯⲛⲟⲩ read as the letter l. 26; join bars ≥ 50 % on both letters ll. 1, 22, 23, 24, 30, 31; bars over ⲃ ll. 17, 19, 31; no dotted ϣ |
| 143 | 56 | 32 | read | 7acf068a | "Lies" l. 1 (⟨ⲣ⟩) and l. 4 (⟨ⲁ⟩); \ⲡ/ l. 9; block ▪ at a line start where the sense needs ⲛ l. 29; smudged ⲟ l. 30; turnover ⲟⲩⲁⲓ̈ⲛⲉ beneath l. 32 (no numeral) kept in l. 32; oblique strokes ll. 11, 25; dotted ϣ l. 32 |
| 144 | 56 → 57 | 31 | read | 94980418 | running-title footnote (`app header`); \ⲟⲩ/ + "Lies ϩⲱⲟⲩ ⲁⲛ vgl. 128, 8" l. 27; kephalaion 56 ends l. 12 ("leer"), 57 opens ll. 13–15; pale middot l. 8; large high point l. 28; ticks over ⲣ l. 6 and ⲟ l. 7; unmarked blank of 72 px l. 22; no dotted ϣ |
| 145 | 57 | 32 | read | 53857534 | "Lies ⲙⲛ ⲛ̄" l. 1 (⟨ⲛ⟩); "Polotsky ⲟⲩⲛⲧⲉⲩ ⟨ϯⲟⲩ⟩ ⲛⲣⲉⲛ" l. 10 (`conjecture`, new variant, uncommitted); ⲣ̣̄ⲣ̣ⲣ̣ⲟ̣ l. 29; oblique ticks over ϩ l. 5 and ⲕ l. 30; group bars at 52/60 % l. 25 and 50/60 % l. 32; no dotted ϣ |
| 146 | 57 | 32 | read | 7dc8c758 | "ⲛⲛϭⲁⲙ oberhalb der Zeile" → \ⲛ̄ⲛϭⲁⲙ/ l. 1 (the point before it a genuine middle dot, confirmed by the user); "Lies ⲁⲣⲁ⟨ⲓ̈⟩ ⲁⲛ (Polotsky)" l. 23 → `correction`; ⟨ⲟⲩ⟩ l. 29; six middle dots ll. 1, 4, 5, 18, 20, 22 and a colon ⁚ before direct speech l. 16; "leer" in mid-line ll. 1, 8, 15; unmarked blanks before an enlarged Ⲉ/Ⲡ ll. 22, 25; no dotted ϣ |
| 147 | 57 → 58 | 33 | read | d50f1d9e | kephalaion 57 ends l. 20 (no "leer", no sign); 58 opens l. 21 (ⲛ̄ⲏ̄), title > ⲧϥⲧⲟⲉ ⲛ̄ϭⲁⲙ ⲛⲉⲧⲣ̄ⲗⲩⲡⲏ < l. 22 (ϥ, not ⲩ, 8×), [Ⲡ]ⲁⲗⲓⲛ ⲁⲛ l. 23; four "Lies": 10 transposition and 11 removal (text as printed), 13 ⟨ϩ⟩, 31 ⟨ⲡ⟩; ⲉⲧⲙⲁⲭϩ̣̀ with ⲭ for ⲕ l. 31 (as printed); dot beside the ϥ descender l. 32; oblique strokes ll. 26, 28, 29, 31; no dotted ϣ |
| 148 | 58 → 59 | 33 | read | af0284a6 | kephalaion 58 ends l. 20 (no "leer", no sign); 59 opens l. 21 (ⲛ̄ⲑ̄), two-line title ll. 22–23 (margin numerals between the title lines → l. 22), Ⲡⲁⲗⲓⲛ ⲁⲛ l. 24; "Am Ende / Am Anfang der Zeile nachgetragen" ll. 3, 4 (new id `added-at-line-edge`, uncommitted); "Lies ⲛ̄ϣⲥⲛ̄ⲥⲏϥⲉ" l. 4 (removal, as printed); \ⲣⲓⲙⲉ/ l. 25; ⟨ⲛ⟩ⲣⲓⲙⲉ l. 29; ⲁⲧⲅⲉ as printed l. 17; ⲯ l. 15 (8×); stroke over ⲃ l. 24; no dotted ϣ |
| 149 | 59 | 33 | read | e5bf0ef1 | no footnotes; ekthesis with a restored enlarged Ⲡ ll. 4 [Ⲡⲙⲁ], 14 [Ⲡ], 29 [Ⲡⲙ]; ⲡⲉϥⲣⲱⲭϩ̀ with ⲭ for ⲕ l. 3 (as printed); ϫ, not ⲭ, l. 21; raised line-end bar over ⲩ l. 8; ⲡ̣̄ with stroke and dot l. 29; letters between lacuna dots ll. 11, 32; strokes over ⲃ ll. 20, 24; no dotted ϣ |
| 150 | 59 | 32 | read | 0f8cf97c | "Lies ⲑⲗⲓⲯⲓⲥ" l. 29 (⟨ⲑⲗⲓ⟩ⲯⲓⲥ); ⲥⲉⲛⲁⲕⲁⲣⲱⲩ as printed l. 15 (first drafted ⲕⲁⲣⲱⲟⲩ, caught on the preview, §3.54); "leer" at the line end l. 16 and in mid-line l. 23; five lacuna dots and a restoration in one bracket l. 32; ⲯ (not ϯ) seven times; bars at 46/60 % on the second letter only ll. 6, 29; strokes over ⲃ ll. 5, 14, 28; no dotted ϣ |
| 151 | 59 → 60 | 33 | read | a4131610 | kephalaion 59 ends with `:—` l. 4; 60 opens on this page; one `conjecture` apparatus entry |
| 152 | 60 → 61 | 32 | read | 2283c2ae | kephalaion 60 ends with `:—` l. 20; 61 opens; top-margin line marked for insertion after l. 3 and a dittography |
| 153 | 61 | 35 | read | 6aa279a4 | side-margin addition at line end; three smaller-script lines 33–35 added later; block ▪ l. 26; three unmatched closing brackets in lines 33–35 |
| 154 | 61 | 32 | read | 7eb00260 | block ▪ after ⲛⲓⲁⲣⲭⲱⲛ l. 20; no new vocabulary cases |
| 155 | 61 → 62 → 63 | 33 | read | e5a3bf69 | kephalaion 61 ends l. 5 with `:—`; 62 opens ll. 6–8 (title with ornaments and points), 63 opens ll. 30–32 (title with diples, no points); "leer" ll. 16, 21, 29; restored enlarged initials in ekthesis ll. 17, 22, 26, 32; enlarged Ⲧ after an unmarked blank ll. 1, 10; oblique stroke on ϩ l. 24; no footnotes; no dotted ϣ |
| 156 | 63 | 34 | read | 8a949eb9 | "Vor der Zeile" side-margin addition l. 26; correction apparatus |
| 157 | 63 → 64 | 34 | read | 3211f2cf | kephalaion 64 opens; printed hatching in five words across pp. 157–158; two `Papyrus schadhaft` lines; haplography correction l. 28; expunged final ⲡ l. 17 |
| 158 | 64 → 65 | 32 | read | 1ce0b76d | bottom-of-page line after l. 20; three damaged lines are cross-hatched; `added-later` footnote; kephalaion 65 opens |
| 159 | 65 | 33 | audited | d112a36 | pilot page; audited 2026-12-10: stroke 14 (50 % → both); dot under the enlarged Ⲡ 28 |
| 160 | 65 | 34 | read | a7f495fe | ligature, correction and dittography apparatus entries |
| 161 | 65 | 33 | read | 12d0a1f8 | header "Kap. LXV: Über die Sonne"; ekthesis list Ⲡⲙⲁϩϥⲧⲁⲩ l. 3, Ⲡⲙⲁϩϯⲟⲩ l. 5 (mid-line after "leer"), [Ⲡ]ⲙⲁϩⲥⲁⲩ l. 11, Ⲡⲙⲁϩⲥⲁϣϥ l. 20, Ⲉⲓⲥⲧⲉ mid-line l. 25; [Ⲡⲁ]ⲗⲓⲛ ⲁⲛ ekthesis l. 31 with no numeral or title (kept in 65); "Lies ⲛ̄ⲧϥⲟⲩⲥⲓⲁ" l. 21 (group bar ⲛ̄ϥ̄); \ⲧⲟ/ l. 29; middot at the line end l. 10; ⲩ' tick l. 1; "leer" ll. 2, 5, 25, 30, 33; no dotted ϣ |
| 162 | 65 | 33 | read | 99b13787 | "Lies" l. 16 (⟨ⲛ⟩); dotted page number ⲣⲝ̣ⲃ; join bars below 50 % on one letter ll. 11, 21; group bars ll. 4, 10, 12, 15, 22, 27, 30; no dotted ϣ |
| 163 | 65 | 32 | read | 2bd4565b | "Lies" ll. 1 (removes ⲛ) and 4 (⟨ⲛ⟩); `⟦ⲡ⟧` l. 25; bottom line (`margin-line`) plus insertion proposal (`conjecture`) for l. 31; enlarged Ⲉ after mid-line "leer" l. 20; no dotted ϣ |
| 164 | 65 → 66 | 34 | read | 0fa6d42f | kephalaion 66 opens; `written-small` lines 6–8; bottom line (`margin-line`); title between its numerals, no numeral line; dotted ϣ ll. 18, 20 |
| 165 | 66 → 67 | 33 | read | ad5ec3c7 | kephalaion 67 opens; new `line-added` id at l. 24; three bottom lines (`margin-line`); l. 26 retained empty without `vac.`; middot l. 11; title between line numbers; dotted ϣ ll. 19, 24 |
| 166 | 67 → 68 → 69 | 34 | read | f92e25a4 | three kephalaion openings; `written-small` l. 6; `parallel` l. 29; apostrophe l. 4; two-line title with numerals between the lines; no dotted ϣ |
| 167 | 69 | 33 | read | 37464932 | three above-line apparatus cases; restoration-source reference l. 16 continues into l. 17; correction and parallel entries |
| 168 | 69 | 32 | read | a07cc45d | two above-line cases; side-margin addition l. 11; dittography; `sic` for a clearly printed but unintelligible word l. 30 |
| 169 | 69 → 70 | 31 | read | 75d22288 | kephalaion 69 ends with `:—` l. 22; 70 opens; apostrophe l. 27; correction |
| 170 | 70 | 31 | read | cfd3138d | conjecture and correction apparatus |
| 171 | 70 | 29 | read | 17edb59e | kephalaion 70 runs through (no numeral); \ϫⲛ/ l. 1 ("über der Zeile"); bare-form footnote "12 ⲙ̄ⲡⲫⲉⲅⲅⲟⲕⲁⲧⲟⲭⲟⲥ" read as an implied "Lies" → ⟨ⲡ⟩ + `correction` l. 12 (new decision §4); [ⲙⲣ̄ⲣⲉ (?) ⲛⲧⲉ ϯϯ]ⲉ split [ⲙⲣ̄ⲣⲉ(?)] [ⲛⲧⲉ ϯϯ]ⲉ l. 29; "leer" ll. 4, 7, 15, 25; unmarked blank + enlarged Ϩ l. 19, "leer" + enlarged Ϩ l. 25; ⲑⲃ̄ⲓⲁⲩ bar over ⲃ l. 19; curved stroke over ⲥ of ⲛⲧⲱϭⲥ̀ ll. 10, 26; ⲓ̣ dot joined to the stem l. 28; no dotted ϣ |
| 172 | 70 | 32 | read | 50abc726 | `added-above` variant "x über der Linie" l. 5; traces above the line end in reversed brackets l. 31 |
| 173 | 70 | 32 | read | 56f06fb3 | `sic`, `grammar`, `parallel`, correction and dittography apparatus; point `∙` l. 4 |
| 174 | 70 | 30 | read | 8de426d5 | correction at l. 12 ("Am Ende lies"); further correction apparatus |
| 175 | 70 → 71 | 31 | read | 6efdb4ad | kephalaion 71 opens; two correction entries |
| 176 | 71 → 72 | 33 | read | 31374bf1 | kephalaion 72 opens; four `papyrus-hole` entries at ll. 26, 28–30 |
| 177 | 72 | 32 | read | ba38121 | "ⲉⲧ am Ende Dittographie" l. 6 → {ⲉⲧ̣}; "zwischen ⲟⲩ und ⲁⲩ Lücke" l. 16 → `papyrus-hole` (variant); \ϥ̄/ l. 25; ⲝ̀ l. 18; ⲡⲡ̄ⲛ̄ⲁ̄ bar from the second ⲡ l. 22; [ϩⲛ̄] bar inside the bracket l. 29; no dotted ϣ |
| 178 | 72 → 73 | 31 | read | 579d8cf | kephalaion 73 opens l. 24 (ⲟ̄ⲅ̄), title l. 25 with ⟨ⲡ⟩ⲫⲑⲟⲛⲟⲥ ("Lies"); "ⲛⲉⲩ ⲛⲉⲩ Dittographie" over ll. 4/5 → {[ⲛ]ⲉⲩ} l. 5; ⲯ in ⲧⲯⲩⲭⲏ l. 5 and ϯⲯⲩⲭⲏ l. 11 (8×); ϯ̣ with a dot under a pale neck l. 1; bar over ⲃ l. 30 (§3.50); no dotted ϣ |
| 179 | 73 | 31 | read | 88bfec3 | apostrophe at a line start before ⲁⲥⲣ̄ⲫⲑⲟⲛⲉ l. 1 (new position); ⲝ̀ ll. 4, 5; nomen-sacrum bar over ⲭⲥ only l. 10; ⲛⲣⲙ̄ⲙ̄ⲙⲏⲉ with three ⲙ l. 22 (as printed); no footnotes; l. 31 missing from the first draft, found on the preview (§3.34); no dotted ϣ |
| 180 | 73 → 74 | 33 | read | 59b02aa | kephalaion 74 opens l. 27 (ⲟ̄ⲇ̄), title ll. 28–29 (numerals between the title lines → l. 28); new sign comma `‚` l. 31; "ϣⲟⲟⲡ ϩⲛ scheint Dittographie" l. 31 and "Lies ⲡⲫⲑⲟⲛⲟⲥ. Desgl. 22" ll. 16, 22 (variants); \ⲓ/ l. 15 (footnote ⲓ̈); "vgl." l. 7; ⲛ̄ϥ̄ join bars measured ll. 20–24; no dotted ϣ |
| 181 | 74 → 75 | 33 | read | f3ed151 | the eight places of the living fire (Ⲡⲙⲁϩⲥⲛⲉⲩ … [Ⲡⲙⲁϩ]ϣⲙⲟⲩⲛ); kephalaion 75 numeral ⲟ̄ⲉ̄ printed on l. 31 beside the last words of 74 (margin note, new decision), title [ⲉⲧⲃⲉ ⲧⲉⲡⲓⲥⲧⲟⲗⲏ (?)] l. 32 wholly restored; ⟨ϩ⟩ l. 29; dotted ϣ ll. 14, 20 |
| 182 | 75 | 34 | read | 10d32165 | printed blanks ll. 9, 20, 27; bar over ⲃ l. 17; upsilon added above l. 21; abrasion l. 29; no dotted ϣ |
| 183 | 75 → 76 | 33 | audited | 16007c9 | pilot page; audited 2026-12-10: strokes 1, 4, 32 (→ both) |
| 184 | 76 | 33 | read | 09788bd7 | different abbreviation bars ll. 3, 6, 17; unclosed restoration l. 10; dotted ϣ l. 14; faint rho dot l. 22 |
| 185 | 76 | 32 | read | b5abd343 | dotted ϣ ll. 19, 25; three distinct bracket cases ll. 28–31; mixed damage l. 32 |
| 186 | 76 | 31 | read | 442e71c7 | ϩ above l. 14; faint third gap dot and thick iota foot l. 19; dotted ϣ ll. 22, 28; printed blank l. 24 |
| 187 | 76 | 32 | read | b86a0471 | ⟨ⲛ⟩ l. 1; dotted enlarged alpha l. 11; above-line word with restored ending l. 21; printed blank, enlarged tau and ⟨ⲗⲟ⟩ l. 26; no dotted ϣ |
| 188 | 76 → 77 | 33 | read | f9ef0bc6 | dotted ϣ ll. 3, 22; block l. 9; 27 dots l. 11; ⲏ above l. 12; unclosed bracket l. 15; enlarged dotted tau l. 19; double sigma l. 27; chapter number and title ll. 30–31 |
| 189 | 77 | 31 | read | 8227ec06 | printed blanks ll. 1–5; second tau above l. 16; repeated tau only in the footnote ll. 16–17; bars across brackets ll. 17, 20; no dotted ϣ |
| 190 | 77 → 78 | 31 | read | 77d713bd | chapter-end point l. 10; title ll. 12–13; dotted ϣ ll. 5, 15, 23; corrections ll. 17, 22; empty brackets then blank l. 18; repetition l. 26; block l. 30 |
| 191 | 78 → 79 | 32 | read | 1e0509fc | dicolon-dash then blank l. 8; number and title ll. 9–10; block l. 13; ϯⲯ l. 16; editorial judgement l. 23; 16 lost letters l. 31; no dotted ϣ |
| 192 | 79 → 80 | 33 | read | 748be31b | dotted header ⲛ; ⲡ̄ after blank l. 3, title ll. 4–5 with two more ⲡ̄; dotted ⲓ without/with diaeresis ll. 13/31; six lost dots l. 32; no dotted ϣ |
| 193 | 80 → 81 | 34 | read | 4321b912 | framed dotted ⲑ (quire 9); conjecture l. 3; open restoration l. 20; numeral l. 23 and title ll. 24–25, eight dotted letters on 24; no dotted ϣ |
| 194 | 81 | 32 | read | ffea57b4 | five points in restoration l. 12; second closing bracket l. 13; dotted ϣ ll. 13, 19; ten lost dots l. 15, ten illegible at end of l. 25; printed blank l. 31; enlarged dotted ⲧ l. 32 |
| 195 | 81 | 31 | read | 9677bb07 | sixteen lost dots with letters l. 1; blurred ⲛ l. 9; shared high strokes ll. 14, 27; fourteen lost dots then dotted ⲭ l. 31; abraded bottom fragment; no dotted ϣ |
| 196 | 81 | 34 | read | fbaa2971 | sixteen lost dots then ⲝ l. 1; mixed restorations ll. 2, 19, 20; abrasion and lone bracket l. 23; ϯϯ l. 24; empty ll. 32–33, repeated 81 l. 34; no dotted ϣ |
| 197 | 81 → 82 | 35 | read | 0c08ea80 | restored 82 l. 1, title ll. 2–3; adjacent shared bars l. 15; earlier ⲁ l. 18; dotted ϣ ll. 22, 32; queried restoration l. 33; abrasion l. 34; twelve lost dots l. 35 |
| 198 | 82 | 30 | read | 8c700f31 | rejected reading l. 5; dotted ϣ ll. 11, 19; lone bracket l. 14; restored blank inside the bracket crossing ll. 17–18; three unquoted lines reported below the page |
| 199 | 82 | 33 | read | f07682cf | abrasion and wide spacing l. 12; sixteen lost dots l. 14; unnumbered correction supplies ⟨ⲉ⟩ l. 16; oblique stroke on ϩ l. 26; lone opening bracket l. 33 |
| 200 | 82 → 83 | 33 | read | 42eee238 | correction supplies ⟨ⲉ⟩ l. 4; 83 opens l. 9, title ll. 10–12 with flank numerals l. 11; abrasion l. 19; two inline queries l. 21; points joined to ⲃ and ⲓ l. 33 |
| 201 | 83 | 31 | read | 0536b144 | two quoted upper-margin additions without an insertion point; ⟨ⲙ⟩ before barred ⲛ l. 24; high bar over restored ⲥⲏⲣ l. 29; five consecutive points l. 31 |
| 202 | 83 | 33 | read | 9baf2efb | replacement l. 5 and queried reading l. 6 in apparatus only; split ϫ l. 10; stain beside fifth lost dot l. 27; joined ⲓ point l. 30; word not understood l. 33 |
| 203 | 83 | 32 | read | 79603476 | above-line ⲃ l. 5; dotted ϣ l. 10; two different forms corrected to ϩⲃⲏⲧⲉ ll. 11, 15; unmarked blank l. 16; cross-reference without a unique target l. 28 |
| 204 | 83 → 84 | 33 | read | 1548ea52 | added-later ϩ ll. 6, 15; added-above ⲥ l. 7; parallel l. 9; dot under ⲡ l. 20 verified below dotsheet cutoff |
| 205 | 84 | 32 | read | f7706d5 | "ⲓ̈ über der Zeile" l. 13 with two ⲓ in the line (text as printed, 168.2); tick over ⲩ l. 2 → oblique; ϫⲉ with a blotted ⲉ l. 5; 15 dots l. 5; [ⲧ]ⲉⲩⲟ as printed l. 17; no dotted ϣ |
| 206 | 84 | 34 | read | 1f45751 | "In ⲛⲉⲉϥ vor dem ersten ▪ ein ⲁ ausradiert" l. 1 → `erasure` (new variant `3db5bf2`); \ⲉϥ/ l. 1; ⟨ⲛ⟩ⲃⲉⲗ l. 26; ⲯ l. 17; bar over ⲃ l. 33; dotted ϣ l. 25 |
| 207 | 84 | 33 | read | 4724ad7 | "Das zweite ⲧ in ⲧⲛⲧⲁⲛⲧ über der Zeile" l. 13 → ⲧⲛ̄\ⲧ/ⲁⲛⲧ; pale tick over ⲡ l. 6 → oblique; enlarged Ⲛ̄ after "leer" l. 31; dotted ϣ l. 1 |
| 208 | 84 → 85 | 33 | read | 3e0680c | kephalaion 84 ends l. 10 ("leer"); 85 opens l. 11 (ⲡ̄ⲉ̄), title ll. 12–14 (margin numerals between rows 12/13 → l. 12), half-tone ϫ l. 13, 13 dots at 19 px pitch; Ⲡⲁⲗ[ⲓⲛ] ekthesis l. 15; block ▪ at the line start l. 25; hairline under ⲁ l. 18 not encoded; no dotted ϣ |
| 209 | 85 | 31 | read | 2aebf04 | \ⲧ/ l. 1, \ϩ/ l. 15 (footnotes); [.] left of the column → ekthesis l. 25; ϩ̣̀ dot joined to the tail l. 31; tick over ⲡ l. 28; blank lower page with scan specks; no dotted ϣ |
| 210 | 85 | 32 | read | 7559d8e | ⲯ ll. 2, 24 against ϯ on the same lines; "Lies ⲉⲧϩⲱⲙ" removes ϥ l. 17 (text as printed); "leer" then enlarged Ⲉ in ekthesis ll. 19–20; high bar over ⲥⲏ[ⲣ] in the interline l. 31; dotted ϣ l. 23 |
| 211 | 85 | 32 | read | 8d1625d | running-title diples in traces only (new decision); pale middot l. 2; apostrophe after ⲣⲉ l. 19; interline bar over ⲏ l. 13; many illegible-dot runs ll. 14–31; ⲙ̅ⲛ̅ⲛ̄ two bars l. 30; no dotted ϣ |
| 212 | 85 | 33 | read | 1bab6da | footnote numbered by a grey block "▪ ⲕⲁϩⲕϩ zu lesen!" → ⟨ϩ⟩ l. 3 by content; "Lies ⲉⲩⲟⲩⲱⲙ" → ⟨ⲙ⟩ l. 19; 21 illegible dots l. 4; bar over ⲧⲗ at the line start l. 7; abraded + 78 px blank l. 29; no dotted ϣ |
| 213 | 85 → 86 | 31 | read | a366260 | kephalaion 85 ends with :— l. 20; 86 opens l. 21 (ⲡ̄ⲋ̄), title ll. 22–25 with margin numerals between 23/24 → l. 23; ekthesis [Ⲡⲁ]ⲗⲓⲛ l. 26; new sign dash ‐ before [ⲡ]ⲁϫⲁⲓⲥ l. 27; no dotted ϣ |
| 214 | 86 | 32 | read | 2555332 | "Lies ⲡⲫⲑⲟⲛⲟⲥ" → ⟨ⲡ⟩ l. 4; ⲯ ll. 1, 24; pale tick ϫ̀ l. 5 (grey 103); dotted ϣ l. 3 (found from reconcile); ⲓ̣̈ dot joined l. 29; Ⲧⲟⲧⲉ in ekthesis l. 31; dotted enlarged Ⲉ̣ after "leer" l. 32 |
| 215 | 86 | 31 | read | 476ed8c | running title without its left diple (encoded as printed); \ⲣⲉ/ l. 1, \ⲧ/ l. 20 (footnotes); dotted ϣ ll. 7, 10, 15; ⲛϥ̄ bar 43/67 → fai only l. 3; "leer" + enlarged Ⲟⲩⲛ ll. 11, 25; [Ⲉⲓⲥ] in ekthesis l. 23; 15 lost dots l. 31 |
| 216 | 86 → 87 | 34 | read | bc02237 | unframed ⲑ at the upper right = end of quire 9 (`quire … right plain`, new id `quire-end`, `64a6cfa`); ⟨ⲛ⟩ l. 8, ⟨ⲉⲛ⟩ l. 17 ("Lies ⲛⲓⲥⲁϫⲛⲉ ⲛⲟⲩϥⲉ", word division kept); kephalaion 86 ends l. 30 with :—, 87 opens l. 31, title ll. 32–33; ϩ̣ dot joined to the tail l. 4; no dotted ϣ |
| 217 | 87 | 32 | read | 4f9f08d | framed ⲓ at the upper left = start of quire 10 (`quire-start`); "Lies ⲡⲁϫⲉϥ" removes ⲛ l. 1 (text as printed); pale middot before ϭⲓⲣⲁⲩ l. 32 (grey 153); ⲛⲛ̄ bar 40/60 → second ⲛ only l. 25; no dotted ϣ |
| 218 | 87 | 32 | read | 0d775eb | \ⲉ/ l. 16; ⲛ⟨ⲧ⟩ⲑⲗⲓⲯⲓⲥ l. 22; "Lies ⲛϩⲁⲉ" replaces ⲏ l. 25 (as printed); kephalaion 87 ends l. 32 with :—; ⲙⲡⲃ̄ⲣⲉ with one ⲣ l. 2 (corrected on the preview, §3.54); ⲛ̄ⲥⲉⲣ̄ⲣⲣⲟ with three ⲣ l. 26 (as printed); no dotted ϣ |
| 219 | 87 → 88 | 34 | read | aab5efe | no running title ("Die Seitenüberschrift scheint zu fehlen", new id `header-missing`, header row optional, `1199904`); kephalaion 88 opens l. 1 (ⲡ̄ⲏ̄), title ll. 2–3, Ⲡⲁⲗⲓⲛ ⲁⲛ in ekthesis l. 4; block ▪ at the line start l. 8; middot at a line start l. 21; papyrus hole in ⲡⲁϫⲉϥ l. 5; l. 34 missing from the first draft (§3.65); no dotted ϣ |
| 220 | 88 | 33 | read | c1b856b | "Das 3. ⲧ in ⲧⲉⲧⲧⲏϭ über der Zeile" → ⲧⲉⲧ\ⲧ/ⲏϭ l. 2 (vocabulary variant `68b2f6e`); \ⲧ/ l. 7; "Lies ⲁⲣⲁⲕ" l. 28 (text as printed); diples in traces (211); ⲝ̀ l. 7; ⲛⲛⲥϩⲓⲁⲙⲉ as printed l. 24; ϯ̣ at the line end l. 29; dotted ϣ l. 9 |
| 221 | 88 → 89 | 33 | read | c6ea24f | kephalaion 88 ends l. 17 with :—; 89 opens l. 18 (ⲡ̄ⲑ̄), title ll. 19–20 (margin numerals → l. 19), Ⲡⲁⲗⲓⲛ ⲁⲛ l. 21; "ⲛ̄ zu streichen" l. 15, \ⲕ/ l. 22; half-tone square Ε read as ⲉ l. 14; 13 illegible dots l. 16; restored enlarged [… Ⲧⲟⲧⲉ] in mid-line l. 33; no dotted ϣ |
| 222 | 89 | 32 | read | af819ee | running title without its left diple (215); "Vor ⲛϩⲏⲧⲥ zu ergänzen ⲙⲙⲁⲩ?" l. 7 (`conjecture`, vocabulary variant `40196cb`); ⟨ⲛ⟩ⲙ̄ⲯⲩⲭⲁⲩⲉ l. 30; bar over ⲃ l. 28; dotted ϣ l. 12 |
| 223 | 89 → 90 | 32 | read | 0d285c2 | kephalaion 89 ends l. 16 ("leer"); 90 opens l. 17 (ϥ̄), three-line title ll. 18–20 (margin numerals level with the middle row → l. 19); «ⲛ̣» l. 10 ("wohl fehlerhaft") and {[ϣ]ⲁϥ} {ⲧⲱⲃⲉ ⲛⲉⲩ ⲛⲧⲙⲛⲧⲛⲁϥⲣⲉ} ll. 11–12 ("zum zweiten Mal wohl Dittographie", vocabulary `a23f7b8`); ⟨ⲙ⟩ⲙⲁⲓ̈ⲧ l. 20; apostrophe l. 23; eta with a broken leg l. 21; no dotted ϣ |
| 224 | 90 | 33 | read | 1886945 | ⟨ⲧ⟩ⲡⲗⲁⲛⲏ + "ⲁ in ϫⲓⲟⲩⲁ nachgetragen" l. 6; "Lies ⲧϥ̄ϩⲁⲏ" l. 11 (text as printed); ⲟⲩⲙⲛⲧⲥ⟨ⲱ⟩ⲣⲙⲉ l. 23 (footnote turned over, §3.66); oblique tick on ⲉ (ⲉ̀ⲓⲧⲉ) l. 9, the first on epsilon; ⲙⲁⲭϩ̀ as printed l. 20; ⲝ̀ l. 33; no dotted ϣ |
| 225 | 90 | 31 | read | c04b9ca | \ϥⲉ/ in ⲛ\ϥⲉ/ⲉⲩ l. 8, \ⲧ/ in ⲛⲥⲁⲡ\ⲧ/ⲥ̀ l. 27 (footnotes); "Lies ⲛ̄ⲥⲉ statt ⲛⲥ̀" → ⲛⲥ̀⟨ⲉ⟩ⲉⲓ l. 29; high point inside a lacuna l. 30 (new decision); "leer" + enlarged Ⲧ l. 14; ⲯ l. 14; dotted ϣ l. 26 |
| 226 | 90 | 30 | read | 6af2138 | "Lies ⲙⲏⲣ" → ⲉ[ⲩⲙ]⟨ⲏ⟩ⲣ̄ l. 16; ⲛϩⲃⲏⲟⲩⲉ as printed ll. 14, 26; two bars over ⲛ̄ⲛ̄ϣⲏⲛ l. 17; Ϣⲱⲡⲉ in ekthesis l. 7, Ⲉⲣⲉ l. 28; no dotted ϣ |
| 227 | 90 | 29 | read | 2841abe | no footnotes; half-tone square Ε at the line end ll. 9, 11; dot under an enlarged Ⲟ l. 19; [Ⲉⲓⲥⲧⲉ] in ekthesis l. 27; ⲛ̄ⲥⲉⲱ̣ⲥ̣ⲕ̣ l. 12 (first drafted with ϣ, word check); no dotted ϣ |
| 228 | 90 → 91 | 31 | read | 2049e1b | kephalaion 90 ends l. 4 ("leer"); 91 opens l. 5 (ϥ̅ⲁ̅), title ll. 6–7 (margin numerals → l. 6), Ⲡⲁⲗⲓⲛ ⲁⲛ l. 8; pale middot l. 4; ϩⲁⲡⲥ̀ l. 28 (first drafted with ⲧ, word check); dotted ϣ ll. 3, 31; no footnotes |
| 229 | 91 | 31 | read | 2e433b0 | "ⲉⲧ zu streichen" l. 7 (text as printed); interline bar over ⲥⲏⲣ at the line end l. 10; ⲙ̅ⲛ̅ⲛ̄ two bars l. 2; ⲙⲙⲏ l. 22 (first drafted ⲙⲏⲏ, word check); bar over ⲃ l. 21; no dotted ϣ |
| 230 | 91 | 30 | read | f186b9a | "ⲛⲓⲕⲁⲧⲏⲭⲟⲩⲙⲉⲛⲟⲥ einmal zu streichen" l. 10 (word printed twice over the line end; text as printed, vocabulary variant `0d1d917`); "Lies ⲙⲛ ⲛϩⲁⲉⲩⲉ" → ⟨ⲛ⟩ l. 30; ⲯ in ⲙⲯⲩⲭⲁⲩⲉ l. 18; oblique on lambda ⲡⲉϥⲧⲗ̀ϭⲟ l. 25; Ⲉⲓ[ⲥ], Ⲉⲧⲃⲉ in ekthesis ll. 6, 26; dotted ϣ l. 5 |
| 231 | 91 | 30 | read | 551e90e | footnote "▪ in ⲡⲛ̄ϫⲁⲉⲓⲥ über der Zeile" l. 12 (138.30); "Lies ⲕⲧⲉⲟⲩⲟ ⲁⲣⲁⲛ" → ⟨ⲟ⟩ l. 13; "Lies ⲛⲛⲉⲓⲇⲱⲗⲟⲛ" → ⟨ⲛⲛ⟩ l. 18; ⲁⲛⲕⲁⲧⲏⲭⲟⲩⲙⲉⲙⲟⲥ as printed l. 7; ϯ in ekthesis l. 12 (67.11); two blurred etas l. 23; no dotted ϣ |
| 232 | 91 | 32 | read | fa60aa7 | no footnotes; running title with four dotted letters; dot right of the rho descender, darkest 113, l. 6 (boundary rule); half-tone square Ε at the line start l. 19; ⲯ and ϯ on l. 5; no dotted ϣ |
| 233 | 91 | 31 | read | d11c91f | "Lies ⲕⲁⲧⲁ ⲧⲟⲩⲛⲟⲩ ⲧⲟⲩⲛⲟⲩ" → ⲕⲁ⟨ⲧⲁ⟩ ⲧⲟⲩⲛⲟⲩ ⟨ⲧ⟩ⲟⲩⲛ[ⲟⲩ] l. 13; pale high point (grey 137) l. 2 (new decision); half-tone line-end Ε with merged arms l. 21 (new decision), square Ε l. 29; bar over ⲃ l. 9; ⲛⲧⲃ̄ⲧ; 16 first drafted with four dots, three (§3.68); dotted ϣ l. 10 |
| 234 | 91 → 92 | 31 | read | e65e4c3 | unnumbered footnote "Über dem Schriftspiegel etwas übergeschrieben" → `app top top-margin-line` (vocabulary `10eab76`); \ϥ/ l. 15; "Lies ⲁⲡϣⲁⲣⲡ" → ⟨ⲡ⟩ l. 22; kephalaion 91 ends l. 23 ("leer"); 92 opens l. 24 (ϥ̅ⲃ̅), four-line title ll. 25–28, margin numerals → l. 26, Ⲡⲁⲗⲓⲛ ⲁⲛ l. 29; middot before a bracket l. 14; dotted ϣ ll. 12, 15 |
| 235 | 92 | 31 | read | e555d0a | "Lies ⲥϩⲛⲏⲩⲧ?" l. 1 (queried → `conjecture`, text as printed); square/merged-arm Ε read as ⲉ ll. 19 (line end), 26, 29, 30; enlarged Ⲧ of Ⲧⲟⲧⲉ in ekthesis after "leer" l. 18; ⲙⲁⲛ̣̄ⲙ̣̄ⲧⲁⲛ two bars l. 13; round spot inside a word not a sign l. 28 (225.3); dotted ϣ l. 13 |
| 236 | 92 → 93 | 32 | read | dadd5de | kephalaion 92 ends l. 6 ("leer"); 93 opens l. 7 (ϥ̅ⲅ̅), three-line title ll. 8–10, margin numerals level with the middle row → l. 9 (223.19), Ⲡⲁⲗⲓⲛ ⲁⲛ l. 11; ⲯ ll. 14, 20; ⲁⲣⲁⲓ̣̈ l. 18; Ⲛ̄ⲧⲁⲣⲉ and Ⲉⲣⲉ open sections ll. 21, 27; no footnotes; no dotted ϣ |
| 237 | 93 | 31 | read | 3623198 | "Lies ⲁⲛⲧⲓⲇⲓⲕⲟⲥ" → ⲙⲡⲓⲁⲛⲧⲓ⟨ⲇⲓ⟩ⲕⲟⲥ l. 8; "Lies ⲡⲓⲥⲉⲓ̈ⲛⲉ" for printed ⲡⲓⲥⲉⲓ̈ ⲇⲉ l. 15 (text as printed, new decision); enlarged Ⲙ in ekthesis l. 10, Ⲧϩⲉ mid-line l. 27; bar over ⲃ l. 6; ⲯ l. 28; ϩⲱϥ l. 27 (word check); dotted ϣ l. 1 |
| 238 | 93 | 31 | read | b88a3bd | heavily damaged: "abgerieben" ll. 10, 13, 14, 20, 21, 29 (indented statement + blank ll. 20/21, new decision); restored enlarged [Ⲡ] in ekthesis l. 7; one bar over ⲛ̣̅ⲥ̅ (tau bare) l. 3; pale raised mark in a dot run not encoded l. 6 (grey 127); l. 20 dot run 7 → 6 before commit (reconcile, §3.23); no footnotes; dotted ϣ l. 4 |
| 239 | 93 → 94 | 30 | read | 4453c61 | kephalaion 93 ends l. 2 ("leer"); 94 opens l. 3 (ϥ̅ⲇ̅, bar first missed, §3.69), title ll. 4–5, margin numerals → l. 4, [Ⲡ]ⲁⲗⲓⲛ ⲁⲛ l. 6; "Lies ⲧⲙ̄ⲛⲧ̄ⲛⲁϣⲧⲙ̄ⲙⲉ" → ⟨ⲛ⟩ l. 24 (three separate bars as printed); high interline bars ⲛ̅ϩ̅ ll. 2, 15 (§3.45); bar over ⲃ l. 13; ⲝ̀ l. 13; no dotted ϣ |
| 240 | 94 → 95 | 30 | read | 15b6d44 | kephalaion 94 ends l. 12 with :—; 95 opens l. 13 (ϥ̅ⲉ̅), title ll. 14–15, margin numerals → l. 14, Ⲡⲁⲗⲓⲛ ⲁⲛ l. 16; "Lies ⲧⲕⲗⲟⲟⲗⲉ" → ⟨ⲧ⟩ in the title l. 15; ⲯ in ⲛⲯⲩⲭⲓⲕⲟ̄ l. 1 with a raised line-end bar; three separate bars in ⲡⲣⲙ̄ⲛ̄ⲃⲣ̄ⲣⲉ l. 4; high interline bar ⲛ̅ⲥ̅ l. 24; enlarged Ⲧ at a line start not in ekthesis l. 25; square Ε l. 28; no dotted ϣ |
| 241 | 95 | 30 | read | 20adbd3 | "12 Lies ⲧⲱⲙⲧ. — 17 Lies ⲁⲣⲭⲱⲛ" → ⲧⲟⲩⲛⲁⲧⲱⲙ⟨ⲧ⟩, ⲛⲁ⟨ⲣ⟩ⲭⲱⲛ; half-tone line-end ⲛ l. 16 (new decision); bare `[` l. 6; high interline bar ⲛ̅ⲥ̅ l. 20; [Ⲧ]ⲕⲗⲟⲟⲗⲉ in ekthesis l. 19; ⲟⲩⲭⲁⲗⲁⲍⲁ l. 27; dotted ϣ l. 22 |
| 242 | 95 | 30 | read | e66eb62 | no footnotes; "abgerieben" at the line end l. 15; half-tone line-end ⲛ l. 10 (241.16); raised line-end bar over ϫ l. 8; enlarged Ⲧⲕⲗⲟⲟⲗⲉ in ekthesis l. 14 and in mid-line after "leer" l. 23; bare `[` at the ends of ll. 29, 30; many illegible-dot runs ll. 11–22; no dotted ϣ |
| 243 | 95 | 29 | read | e91ff42 | "27 ⲁ in ⲟⲩⲁⲑⲟⲩ über der Zeile" → ⲛⲥⲉⲟⲩ\ⲁ/ⲑⲟⲩ; Ⲧⲟⲧⲉ in ekthesis l. 11 and smaller enlarged Ⲧ / Ⲡ opening sentences in mid-line ll. 11, 18 (new decision); line-end ⲛⲓ[ⲁⲣ]ⲭ̣ⲱ̄ l. 20; ⲡⲛϫⲁⲓ̈ⲥ without a bar l. 12; ⲛ̄ⲥⲉⲁⲙⲕⲟⲩ as printed l. 22; dotted ϣ ll. 5, 23 |

Next unread page: **244** (blocked until the second-volume scans are supported, §2).

---

## 2. Open items

- **Coordinator review before merge:** p. 171.12's bare-form footnote is provisionally encoded as an implied "Lies" adding ⟨ⲡ⟩; the source could instead report the manuscript form. Keep this residual risk explicit unless the scan and editorial conventions resolve it. Cross-hatching on pp. 157–158 is now encoded as `▨` (`hatching`); page-condition notes state its extents.

- **Second-volume scans (pp. 244 l. 21 onward) need tool work before they are read.** `keph_p244_cont.jpg` and
  `keph_p245`–`keph_p291` come from the German *Zweite Hälfte* PDF (Böhlig 1966, Lieferung 11/12) and are **1700×2200**, not
  1553×2258; p. 244 l. 1–20 is on the first-volume scan, l. 21 onward on `keph_p244_cont.jpg`. The tools assume the
  first-volume geometry: `compile_draft.py` writes `lrx="1553" lry="2258"` into the `<surface>` and uses the column
  window `X0, X1 = 440, 1430`; `render_print.py` and `review_images.py` crop `Y0, Y1, X0, X1 = 105, 1915, 330, 1480`. Pages 177–243
  are unaffected. Before p. 244 is read, decide how the continuation scan is referenced in the TEI (one `<graphic>` per
  scan) and make these values follow the image size (or add a per-volume setting); re-validate all pages afterwards.
  The ledger's "must open as 1553×2258" check applies to pp. 010–244 only.
  The routine of 2026-12-27 stopped here: p. 244 was not read (240–243 done), because reading only its first 20 lines would leave a
  partial page and the tool change needs the decision above first. Until it is made, every routine run will find 244 as the next
  unread page and has nothing it can read.

- **Audits** with the strict method (§3): 025–048, 050–120 (status "read"). (010–017, 049, 159 and 183 were audited on 2026-12-10;
  32 corrections on 11 pages, so these pages are worth the cost; see §6.)
  033 first: 33.20 had two letters the page does not print (ⲉⲧϩⲁⲥϫⲏϥ for ⲉⲧϫⲏϥ, found 2026-11-15). Every audit now
  includes `measure.py joins` and `spaces` (skill step 7a), which the pages before 035 never had.
- **ϯ or ⲯ in ⲯⲩⲭⲏ.** On 084–085 the first letter of ⲧⲯⲩⲭⲏ / ⲧⲉϥⲯⲩⲭⲏ has arms curving upwards and a stem through the baseline (8×),
  i.e. ⲯ, and is encoded ⲯ (82.21). Earlier pages encode the same word with ϯ (030, 031, 061, 063, 077: ϯⲩⲭ-; 080: ϯⲓⲥ). Audit
  those occurrences at 8× against a straight ϯ on the same page and correct them in an audit commit.
- p. 019: our note reads the footnote on ⲥⲏⲣ as "ⲥ̄ⲏ̄ⲣ̄ no overline"; check the footnote wording on the scan during its next
  audit.

---

## 3. Method lessons (hard-won; apply every session)

**The image decides. Tools only propose.** Each tool sees one aspect; the answer comes from combining
measurement, several zoom levels and reading. Never change a reading to make a tool total come out.

What went wrong on 018/019 (2026-11-13) and must not happen again:
- Lacuna runs were padded to a whole-line blob total from `measure.py dots`. That total ignores bracket
  positions, so dots after a `[` were moved into the run before it, and sublinear dots were invented on
  letters that carry none (e.g. ⲉⲧⲁⲛⲓⲧ). Runs after a bracket were guessed as 3.
- Strokes were not measured at all on 019.
- Letters were misread at low zoom: ⲏⲡⲉ read as ⲛ̄ⲡⲉ; ϯ read as ⲧ; ϩ (reversed-S form) read as ⲥ or ⲧ;
  a ⲓ̣ dropped from ϣⲁⲩⲥⲙⲓⲛⲉ; a ϯ invented before ⲃⲣⲉ.

Strict method:
1. **Read every word at ≥ 4×.** 1.6–2.4× sheets are for orientation and counting only.
2. **Count every run separately, segmented at the printed brackets.** Get dot x-positions with
   `measure.py dots PAGE y0 y1 x0 x1` and bracket x-positions with `measure.py assign` (brackets show as glyphs
   about 6 px wide). Count dots between the bracket positions. Cross-check against the zoom by eye.
3. **Zoom halves overlap** (e.g. x 940–960): the same dot appears at the end of one strip and the start of the
   next. Convert strip pixels back to page x (x0 + px/scale) before adding counts.
4. **Faint dots exist** (area 4, e.g. p. 018 l. 10 x 609) and **specks exist** (blobs from the line above, the
   top hook of a bracket, German text). Every disputed blob gets a 6× zoom.
5. **`reconcile` is a check, not a target.** It only counts blobs of area ≥ 6 whose top lies ≥ 2 px below the zone
   centre. It therefore flags, without an error in the reading: dots of area < 6; dots at line-centre height (all-dot
   lines); a dot inside a letter's box (dotted ϣ, a dot joined to the letter, 30.13 ⲃ̣); a dotted letter inside a
   restoration (30.18 [ⲉ̣]); printed punctuation (30.11 colon, 34.12 point); "leer"; letter feet in title lines (34.15).
   Every remaining flag is explained by one of these with exact positions; otherwise the reading is wrong. Since
   2026-11-14 the tool counts uncounted gaps as 0 (it used to crash on them).
6. **Measure strokes on every line** (`measure.py strokes`), then crop each stroke at 4×. Bars from the previous
   line's ϩ/ϣ/ϥ descenders and the top serif of a bracket (31.27) show up as false strokes; curved strokes can be
   missed by the detector. The ≥ half-a-letter rule is decided on the pixel rows (item 10), not on the tool's %.
7. **Sublinear dots:** ϥ/ϩ/ⲣ dot sits left of the descender. A dotted ϣ has a separate dot in the lower bowl;
   compare with an undotted ϣ on the same page before accepting it. Look at every ϣ at 8×: the dotted ones show a
   small round dot sitting in the lower loop, apart from the stroke; the tail of ϣ is a curve joined to the letter.
   On 020–023 six real dots were first written off as "the tail of ϣ" because a tool flag was taken as the answer
   instead of looking (2026-11-14). A blob scan (small components inside a letter's box) can point to places worth
   a look, but it neither proves nor rules out a dot — the decision is made on the zoom.
8. **Audit sheet:** 4× strips of five lines in three overlapping x-ranges (370/440–780, 760–1100, 1080–1430);
   compare each against the draft rows printed alongside.
9. **German statements:** look each formula up in the vocabulary and encode its id; never paraphrase it in a note.
   Check where printed brackets stand around a statement (a bare `[` at the line start is a separate loss).
10. **`strokes` percentages are not the extent.** The detector merges a stroke with neighbouring ink. For every
   stroke over two letters, take the bar's x-extent on its densest pixel row (grey < 130, a few rows above the
   letters) and each letter's ink extent in the x-height band; the stroke goes on a letter only if it covers ≥ 50 % of
   it. Examples where the tool said both and the pixel row said one: 25.4 ϩ 38 %; 30.1 ϩⲛ (ϩ 43 %), 30.2 ϩⲙ (40 %),
   31.26 ⲛϥ (46 %), 31.28 ⲙⲛ (47 %), 32.18 ⲗⲗ (16 %), 34.5 and 34.6 ⲙⲛ (47 %). State the measured % in a `print` note.
11. **Footnote numbering:** check each footnote lemma against the line by the margin numerals (029: footnote "12"
   belongs to l. 13). Use `printed=N` on the app row.
12. **Final check:** `render_print.py` preview beside the scan, line for line, then `review_images.py`.
13. **Lower-zone sheets for ϣ.** A sheet of the band y−12…y+14 of every line at 2.4–2.6× shows each ϣ's lower bowl
   well enough to pick out dotted ϣ (31.8 and 33.23 were found this way and confirmed at 8× against an undotted ϣ).
   A blob scan of that band is too noisy (letter feet) to be useful.
14. **Strip joins (2026-11-15).** The left and right 4× halves overlap at x 940–960; a letter at the edge is easily
   written twice or one invented: 037.26 ⲉϥⲛⲁⲱⲱⲡ for ⲉϥⲛⲁⲱⲡ, 038.4 a ϯ before ⲡⲁϫⲉϥ that is the ⲡ itself. Both were
   caught only on the print preview / a join strip. Run `measure.py joins NNN` and compare every line before compiling.
15. **Word division (2026-11-15).** 038.32 ⲧⲙ̄ⲡⲥⲁⲙⲡⲓⲧⲛⲉ had been split into two words by eye. `measure.py spaces NNN`
   compares blank runs with the reading; every difference is explained (enlarged-letter legs, dot runs, unmarked blank,
   bracket-narrowed space, margin numerals) or the reading is corrected.
16. **Measure blank widths (2026-11-15).** Estimated widths of unmarked blanks were wrong by up to 120 px (035.13: 165
   written, 43 measured). Take the width from the x-height band (`spaces` prints it) and an ordinary 20 px space before an
   enlarged letter is no `%` (039.34).
17. **A stroke over two letters that covers neither by half (2026-11-15, 42.1).** The ≥ 50 % rule assumes the bar lies
   mostly over one letter. When the bar is centred on the join and covers both letters below 50 % (42.1 ⲙⲛ: 47 % / 46 %),
   it is encoded on both, so that a printed stroke is never dropped; the measured % goes in the `print` note.
18. **Dots that a tool does not see (2026-11-15).** A sublinear dot joined to the foot of ⲓ (the "!" shape, 43.17, 44.2) or
   of ϩ (44.22) is a real dot: encode the letter as dotted and say in the note that reconcile misses it. The dot of ⲣ is
   sometimes printed right of the descender, at its foot (41.11, 41.20, 42.5); it belongs to the ⲣ. Decide both on an
   8–10× zoom.
19. **Footnotes are read in full before the notes are written (2026-11-15).** On 041–044 every page had a footnote that
   changed the text (added-above letters, corrections, sic); read the footnote block at 2× together with the last lines.
20. **Dots below the ink threshold (2026-11-15, 048).** On some pages whole dot rows are printed so pale that `measure.py dots`
   finds only a few blobs or none (048.11, 22, 23; 046.1–12); one dot can also fall apart into 1-px pieces (050.11 x 973).
   Count such rows only on 4× sheets in two overlapping halves, converting strip x to page x, and say in the `print` note that
   the count rests on the zoom. Never take the tool count.
21. **The print preview catches what the strips miss (2026-11-15).** On 050 the preview showed a letter written that the page
   does not print (050.2 ⲁⲣⲱⲟⲩ for ⲁⲣⲱⲩ) and a dot run one short (050.11). Compare every line of the preview with the scan
   before the review image, and re-zoom at 6–8× wherever the two differ.

22. **Pale pages (2026-11-16, 055).** Where a page is printed pale, strokes often stay above grey 130 on every row and the
   `strokes` detector misses them. Decided: such a stroke is confirmed at 6–8× and measured on a pixel map at grey < 170
   (or < 180); the threshold is stated in the `print` note. Single-letter strokes on such pages may rest on the zoom alone
   (055.24 ⲣ), which the note says.
23. **Dot runs across the strip join, again (2026-11-16).** 054.29 (9 → 8) and 055.28 (3 → 4) were miscounted where the two 4×
   halves overlap; both were caught by reconcile/spaces and fixed on a 5× zoom. Decided: every dot run that crosses
   x 880–960 is counted from the `dots` x-positions (or `spaces` gaps), never by adding the two halves by eye.
24. **Line 1 can be missing from `bands` (2026-11-17).** On 059 and 060 line 1 is a row of dots only, and the first band
   listed is l. 2. Decided: before reading, zoom on the strip between the running title and the first band and match the
   first band against the margin numeral "1"; the y of an all-dot line comes from `dots` on that strip.
25. **Reconcile still finds dotted ϣ the first draft missed (2026-11-17).** 56.5 (ⲙⲡϣⲁⲣⲡ) and 58.7 (ⲡⲁⲡϣⲁⲣⲡ) were written
   undotted at 4× and found only from a reconcile flag; 57.25 and 59.27 (a ϥ dot) from the 8× stroke and ϣ checks. Decided:
   the lower-zone ϣ sheet (item 13) is made before the first compile, not after, and every reconcile flag on a line with ϣ,
   ϥ or ϩ gets an 8× zoom of those letters.
26. **Long dot runs are counted from the positions (2026-11-18).** 065.31 had a run of 15 written as 14 by eye on a 2× sheet;
   reconcile caught it. Decided: every run of 10 or more dots is counted from the `dots` x-positions (pitch about 26 px), never
   by eye, and the first and last x go in the `print` note.
27. **Pale pages: position finder, zoom decides (2026-11-18, 062).** On a page printed pale, a blob finder at grey < 140–160
   (dilated by 1 px) gives one blob per dot where `measure.py dots` at 130 breaks dots into pieces of area 1–5. Decided: such a
   finder may be used to locate dots (the threshold goes in the note), the count is still checked on the 4× halves, and
   reconcile flags on that page are explained by the threshold.
28. **What a dotted ϣ is (2026-11-18, 62.2).** Specks that lie on the line of ϣ's tail (which curves down to the left) are not a
   dot. Decided: a ϣ is dotted only when a round dot stands inside or just below the lower bowl, apart from the tail, as in
   62.23, 62.26 and 63.17 (each compared at 8× with an undotted ϣ on the same page).
29. **Glyph boxes at the strip join (2026-11-19).** 069.29 ⲛⲉⲙⲉⲩ was written ⲛⲛⲉⲙⲉⲩ: the ⲛ at x 809–824 stood at the end of the
   left 4× half and the start of the right one and was read twice; `joins` did not show it (the word lay left of x 880), the print
   preview did. Decided: for every word that crosses x 800–960, count its letters against the glyph boxes of the line (one box per
   letter, ⲓ as a narrow box) before compiling; the joins sheet alone is not enough.
30. **Lines missing at the page top (2026-11-19, 070).** When the first lines of a page are rows of dots, the margin digits give the
   line y-values; a band list that starts at the second line is shifted by one (070: the first band was l. 2). Decided: on every page
   whose first band holds only dots, match the margin numerals "1" and "2" on a zoom before numbering (extends §3.24).
31. **Letters invented inside a word the zoom shows clearly (2026-11-20).** 073.24 ⲥⲉϩⲱⲩ was written ⲥⲉϩⲱⲟⲩ although the 4× strip was
   clear; only the print preview showed it. Decided: after drafting a line, count the letters of every word of six or more letters against
   the line's glyph boxes (`measure.py assign` or the scratch listing) before moving to the next line, not only at the strip join (§3.29).
32. **A dot written from memory of the neighbours (2026-11-20).** 074.29 had a dot under ⲣ of ϩⲛⲙⲟⲣⲫⲁⲩⲉ that the page does not print
   (the four dots stand under ⲫⲁⲩⲉ); reconcile caught it, and 073.22 had a dot under ⲗ of ⲁⲃⲁⲗ that the 8× zoom ruled out. Decided:
   every sublinear dot in a run of dotted letters is matched to a blob x-position (`dots`/`assign`) and the letter whose ink column holds it;
   the eye only proposes the run.
33. **Half a letter at the strip edge read as another letter (2026-11-21, 80.30).** The left 4× half ended inside the ⲡ of ⲡⲁⲏⲣ;
   its right half at the start of the right strip looked like ⲧ, and the word was first drafted "ⲡⲁⲧⲁⲏⲣ". Decided: wherever a word
   crosses x 770–800 or 1090–1110, the letters are counted against the glyph boxes before the line is written (extends §3.29 to both
   strip joins), and a letter that appears at the very start of a strip is accepted only if its glyph box starts there.
34. **Lines written from a sheet but never into the draft (2026-11-22, 082.29–34).** Six lines of 082 were read on the 4× strips
   but the draft stopped at l. 28; the review image showed the gap. Decided: before compiling, count the draft rows against the margin
   numerals of the page (the last numeral = the last row) — `validate.py` checks contiguity, not completeness at the end.
35. **ⲯ against ϯ (2026-11-22, 084).** The font prints ⲯ with arms curving up and a stem through the baseline, ϯ as a straight cross
   sitting on the baseline. Decided: every ϯ/ⲯ before ⲩⲭⲏ, ⲓⲥ or in ⲡⲙⲁϩⲯⲓⲥ is decided on an 8× zoom, never from the word.
36. **A letter dropped inside a clear word (2026-11-25, 090.4).** ⲉⲕⲁϫⲟⲟⲥ was drafted "ⲉⲕϫⲟⲟⲥ" from a clear 4× strip; only the print preview
   showed it. §3.31 asks for the count on words of six or more letters; this word has seven and the count was skipped. Decided: the
   per-line glyph-column listing (`cols`) is printed with every pair of 4× strips, and every word of five or more letters is counted
   against it before the line is written.
37. **A stroke decision written against its own measurement (2026-11-25, 086.2).** The pixel row gave ⲙⲛ 45 % / 50 % (→ ⲛ only), the note said
   so, but the draft line kept `ⲙ+ⲛ+`; the preview showed it. Decided: after writing a `print` note with a measured stroke, re-read the draft
   line and check that its markup says what the note decides.
38. **A letter misread from a clear 4× strip, again (2026-11-26).** 092.14 ⲉϥⲁⲟⲩⲱⲥϥ was drafted with ϣ for ⲥ, and 092.27 ϭⲱⲱ̣ⲛⲧ with a dotted ϣ
   for a tail-less ⲱ under a dot; the print preview and an 8× zoom caught both. Decided: every ϣ the draft writes is checked at 8× for its tail (a ϣ
   without a tail below the baseline is ⲱ or ⲥ), together with the dotted-ϣ check of item 13.
39. **A dark square at a line end is not a block until the pixel rows say so (2026-11-26, 095.23).** The line-end mark of 95.23 looked like a block at
   4× (a solid square at grey < 200), but at grey < 110 it shows the two legs and diagonal of ⲛ, and it begins ⲛ[ⲁⲅ]ⲅⲉⲗⲟⲥ of the next line. Decided:
   before a line-end block sign is encoded, its pixel rows are read at grey < 110–130 for letter strokes and the next line's first word is checked
   for a letter it could begin. (93.30 passes: a tapering solid mark 8 px wide with no strokes.)
40. **A broken letter is not two letters (2026-11-26, 091.28).** The right leg of ⲡ in ⲧⲁⲡⲧⲏⲩ is broken at its top and looked like ⲓ under a point at 4×.
   Decided: a "ⲓ" that stands where a two-legged letter's leg would be is checked on the pixel rows (bar continuity) before it is written.
41. **A letter seen only on the orientation sheet (2026-11-27, 100.31).** The 0.8× orientation sheet suggested ⲙⲡⲧⲟⲩⲑⲃⲓⲟ; the 4× strip and a 6× zoom show
   ⲙⲡⲟⲩⲑⲃⲓⲟ with no ⲧ. Decided: nothing is written from the orientation sheet; a word whose letter count differs between the orientation sheet and the 4×
   strip is zoomed at 6–8× and counted against its glyph columns.
42. **The top of ⲃ is not a stroke, a bar above it is (2026-11-27, 100.26).** The flat top of ⲃ is reported by `strokes` on almost every line; on 096–100
   these were all checked on the 4× strips and written off as "top of ⲃ". On 100.26, 27, 31, 33 a separate bar stands above ⲃ with a gap between (8×). Decided:
   a bar over ⲃ is encoded only when the 8× zoom shows it apart from the letter; the top of ⲃ alone is never a stroke.
43. **A pale round spot is not a printed mark (2026-11-27, 97.26/27).** A grey round spot between two lines (darkest grey 136 against about 70 for print) is a
   blemish of the scan. Decided: a spot whose darkest pixel is above grey 120 and that has no counterpart in the line's dot rhythm is not encoded; the note gives
   its position and grey value.
44. **A footnote reading is copied letter for letter, strokes included (2026-11-28, 103.21).** "Lies ⲛ̄ⲁⲓⲱⲛ" was first written as the reading ⲛⲁⲓⲱⲛ
   without its stroke; the print preview's apparatus line showed it. Decided: every `app` reading is compared with the footnote on a 2× zoom of the footnote
   block before compiling, including strokes and diaereses.
45. **A thick bar in the interline is measured against both lines (2026-11-28, 105.5/6).** A straight bar three rows thick between two lines (105: 530–569,
   rows 506–508) can be a stroke over the lower line or a mark under the upper one. Decided: it is compared with the raised strokes of the same page (gap to the
   x-height, thickness) and with both lines' letter extents; it is encoded by the ≥ 50 % rule on the line whose letters it covers and fits as a stroke, and the other
   reading is stated in the `print` note as a residual risk.
46. **A sign spaced differently from its precedent (2026-11-30, 108.8).** The block inside the restoration of 108.8 was first written "[ⲛ..▪ ⲛⲉⲓ̈]" without the space
   that 68.4 and 75.8 put before a block standing at the dot pitch; it was found while encoding the same case on 110.14 and corrected (`c1ec683`). Decided: before a
   sign is written, `signs.py` (or the drafts of the pages it lists) is checked for how the same printed case was spaced, and the draft follows it.
47. **A habitual spelling written over what the page prints (2026-12-01, 111).** ⲱⲟⲩ was drafted for ⲱⲩ in six words of 111 (ⲉⲧⲁⲩϣⲟⲩⲱⲩ, ϣⲟⲩⲱⲩ ×4, ⲁϫⲱⲩ) and once on
   115.22 (ⲉⲣⲱⲩ, found after commit), ⲡⲙⲛⲧ for ⲡⲓⲙⲛⲧ (111.10) and ϣⲱⲛⲧ for ϣⲛⲧ (111.26); the 4× strips were clear, the eye supplied the expected form. The
   glyph-column count caught all of them. Decided: every word with ⲱⲟⲩ / ⲱⲩ, ⲟⲩⲱ, and every word whose form has a common variant, is counted against
   the glyph columns before the line is written, and after compiling a word check (letters per word against ink columns per word, on lines without dots
   or brackets) is run on every page; each word with more letters than columns is explained (merged ⲧⲡ, ⲙⲙ, ⲙⲧ, supplied letters) or corrected.
48. **Small pale points (2026-12-02, 117–119).** Three points near the ink threshold were met: under ⲡ of 118.16 on the line's dot row (darkest grey 130, area 2), under ⲥ of 117.31 below the line (155, 2 × 2 px), and at mid-height in the word space after ⲙⲛ of 119.31 (139). Decided: a round point
   on a line's sublinear dot row directly under a letter whose darkest pixel is ≤ 140 at an 8× zoom is a sublinear dot of that letter (118.16; residual risk in the note); one paler than 140 there is not encoded
   (117.31, as §3.43); a point at mid-height standing alone in a word space is a middle dot whatever its size or greyness (77.31), so 119.31 is `·` — it was first written off by §3.43 and corrected in its own commit
   (`4083888`). §3.43 stays for spots between lines that have no place in the dot rhythm or the word spacing.
49. **Words checked against their glyph columns only after the commit (2026-12-03, 121–125).** The word check of §3.47 was first run after 121 was committed and showed two words the page does not print (121.2 ⲛⲟⲩⲡⲡⲧⲱⲙⲁ for ⲛⲟⲩⲡⲧⲱⲙⲁ, 121.21 ⲉⲧϣⲱⲗⲏ for ⲉⲧϣⲗⲏ; corrected in `e47794c`); the same check before compiling caught 121.8/26/27 ⲱϣϥ for ⲱϥ, 124.17 ⲛⲧⲡⲥⲁ for ⲛⲡⲥⲁ and 125.9 ϩⲙⲡⲡⲛⲉⲩⲙⲁⲧⲓⲕⲟⲛ for ϩⲙⲡⲛⲉⲩⲙⲁⲧⲓⲕⲟⲛ. On 124 the last line (thirty pale dots, l. 32) was missing from `bands` and from the draft and was found only on the print preview (§3.24, §3.34). On 121 the first stroke decisions were read off hand-counted ASCII pixel maps and were off by up to 4 px (ⲛⲛ 1, ϩⲛ 5, ⲛⲛ 11 had to be reversed). Decided: (a) the word check runs on every page before the first compile, and every word it flags is zoomed at 5–6× in one sheet and decided there; (b) the draft rows are counted against the last margin numeral before the first compile, also when the last line is all dots; (c) the ≥ 50 % stroke rule is decided on numbers computed from the image (the bar's densest row against each letter's ink columns in the detected x-height band), never on columns counted by eye on a printed pixel map; (d) `decompile.py` rewrites the draft from the TEI, so a correction is made in the draft *after* decompiling, never before.
50. **A bar over ⲃ that touches the letter (2026-12-04, 127).** On 127 the bars over ⲃ (127.1 ϩⲃ̄ⲥⲱ twice, 127.6, 127.19, 127.21) stand two to three rows above the letter's own flat top and are wider than it, but at grey < 130 they are joined to the top by one narrow row, so the detector and a quick look both take them for "the top of ⲃ" (§3.42). Decided: every ⲃ is checked on an ASCII pixel map of rows y−30…y−10; a run of dark rows wider than the letter's top, separated from it by a row that is lighter or at most 2–7 px wide, is a stroke on ⲃ; a single block that is the letter's top is not. The rows go in the `print` note.
51. **Bars beside a title line are measured before a sign is made of them (2026-12-07, 133.5).** The two short bars level with the top of the title of
   kephalaion 55 were first taken for free-standing dashes framing the title, and a new sign type `dash` was committed; a 6× zoom of the whole opening
   showed that they are the strokes over the marginal numerals ⲛ̄ⲉ̄, which stand below them between the two title lines (reverted before the page was
   committed; the commit and its revert were dropped from the branch). Decided: before a new sign type is added, the mark is located on a 2–6× zoom of
   the whole chapter opening and checked against the margin numerals, ornaments and strokes of the same opening (as §4 2026-11-25 for the numerals).
52. **A double letter written from the common spelling (2026-12-08, 138).** ⲙ̄ⲡⲛⲁⲃⲉ (138.18) and ⲙ̄ⲡⲉⲧⲁⲩϫⲓⲧϥ (138.28) were drafted as ⲙ̄ⲡⲡⲛⲁⲃⲉ
   and ⲙ̄ⲡⲡⲉⲧⲁⲩϫⲓⲧϥ, the forms the same page prints elsewhere (ⲙⲡⲡⲉⲧϫⲁⲥⲉ ll. 4, 19); the 4× strip was clear and an 8× zoom with the pixel rows showed one
   ⲡ (two legs). Decided: every ⲙ̄ⲡ / ⲙ̄ⲡⲡ before a noun is counted against the glyph columns of that word on the same line before it is written (extends §3.47
   to the doubled ⲡ of the article).
53. **A letter that changes shape between the sheet and the pixel columns (2026-12-09, 145.7).** On the 4× sheet the ϣ of ⲉⲧⲁϥϣⲛ̄ⲧϥ̄ looks like ⲱ (three
   stems, the tail faint); the glyph columns (ϥ 692–707, ϣ 709–728 with the tail at 720–725 down to row 578, ⲛ 729–746, ⲧ 747–763, ϥ 764–776) show no ⲱ.
   Decided: a word whose letters at sheet scale give an unexpected form is read on its glyph columns and pixel rows before it is written (extends §3.47).
54. **A word written from the expected spelling (2026-12-10, 150.15).** ⲥⲉⲛⲁⲕⲁⲣⲱⲩ was drafted ⲥⲉⲛⲁⲕⲁⲣⲱⲟⲩ, the usual spelling; the line-for-line comparison
   with the print preview showed one letter fewer in the scan, and a 5× zoom showed ⲱ followed directly by ⲩ. Decided: in the preview comparison each word's
   letters are counted against the scan, not read for sense, and a mismatch is settled on a zoom before the page goes on (extends §3.52).
55. **A whole line missing from the draft, again (2026-12-10, 179.31).** The draft of 179 stopped at l. 30; the print preview showed the scan's l. 31 with
   no row beside it. §3.34 asks for the count of draft rows against the last margin numeral before compiling; it was skipped because the last sheet (lines 29–30)
   ended the pair of strips. Decided: the last sheet of every page is made for the last margin numeral, and the draft's last row number is compared with it
   before the first compile (`grep -c` of the numbered rows = the last numeral).
56. **Sublinear dots checked one by one against the letter above them (2026-12-10, audit of 010–017, 049, 159, 183).** Three dots were encoded
   on the neighbouring letter or missed: 11.20 ⲡⲁⲡⲟⲥⲧⲟⲗⲟⲥ̣ (dot under ⲥ, encoded on ⲟ), 11.25 ⲛ̄ⲥⲉϫⲁⲗⲟⲩ̣ (under the stem of ⲩ, encoded on ⲟ), 17.16 ⲟ̣ⲩ̣ⲛ
   (second dot under ⲩ missed). Neither the 4× sheets nor reconcile show this: the count per line is right, only the place is wrong. Decided: every
   audit (and every new page) pairs the k-th sublinear dot of a line (small blob 3–14 px below the measured baseline, detached from the letter above)
   with the k-th dotted letter of the reading on one contact sheet (crop around the dot, tick under the dot centre, label word/letter) and reads the
   sheet once; count mismatches are settled in pixels (most are dots joined to a descender, a parenthesis tail or a dot run). Tool: `dotsheet.py NNN` (skill step 7b).
57. **Letters added from the expected spelling, again (2026-12-10).** The audit found three more words written with a letter the page does not print:
   15.34 ⲉⲛⲁϣⲱⲟⲩ (printed ⲉⲛⲁϣⲱⲩ), 13.7 ϩⲓⲱⲟⲩ (ϩⲓⲱⲩ), 14.25 ϯⲧⲩⲭⲁⲩⲉ (ϯⲩⲭⲁⲩⲉ). Each was found by counting the ink columns of the word against its
   letters (`h.py info`-style column list on the word's band). §3.54 holds: a letter count is taken for every word whose spelling is "normalised"
   by habit (ⲱⲟⲩ/ⲱⲩ, ϯⲧ/ϯ), not only where the sheet looks odd. Footnote Coptic is read at 5× like the text: two footnote conjectures were
   wrong (10.5 ⲧϣⲛⲏ for ⲧϣⲏⲛ; 14.12 ⲁⲧⲛⲡⲁⲛⲧ̣ⲓ̣ⲇ̣ⲓ̣ⲕ̣ⲟ̣ⲥ̣, no stroke and two more dots).
58. **A whole row of missing contact tiles (2026-12-15, 194.13).** The dot sheet found no points: its baseline at y806
   put the minimum point centre at y809, below all five. If a whole row is pink, check the baseline against
   the scan and pair the points independently (§3.56). Here a 10× zoom confirms ϣ, ⲁ, ⲙ, ⲛ and ⲕ at x642,662,683,760,1258.
   Also look below the window for an enlarged initial (194.32, ⲧ at x557/y1597).
59. **Two counting errors can cancel (195.15, 2026-12-15).** Reconcile gives 10/10, but it includes the
   foot of the margin digit at x486/y881 and misses the faint sixth dot at x1125/y884 (area 5). Check
   the individual positions on a long run even when the totals agree (§3.2, §3.5). The fifth and seventh
   dots at x1098 and 1151 flank a visible sixth at 10×; spacing alone would not supply it.
60. **A false contact tile on an empty row (196.33, 2026-12-15).** Check the row boundaries before
   treating a tile as a letter point. The bar of the numeral on 34 sets the detector's baseline to
   y1664; the window then clips the top of ⲁ at x997–1001, y1676–1679. At 10× the stem continues
   below the cutoff. The body of 33 is empty, as is 32; neither gets a dot, loss or vacancy (§4, 165.26).
61. **Two shared bars need not have a bare letter between them (197.15, 2026-12-15).** Measure
   each level separately. At y900, x797–814 covers 8/15 of ⲛ and 7/13 of ϥ. At y891–893, x819–859
   covers only 2/13 of ϥ but all of ⲑ and 14/16 of ⲃ. The short run at x847–854 is the top of ⲃ.
   Check that the two groups survive compilation, not just that all four letters look barred.
62. **A white seam through one letter (202.10, 2026-12-15).** Before ⲉ, x927–947 has two
   ink groups. At 12× the same narrow vertical break interrupts both the crossing and the
   flat base of ϫ. Compare the intact ϫ in the same line and at 202.1: one letter, not two
   signs or a gap. Check the whole outline when a column count gives an extra group.
63. **A small dot below the dot-sheet cutoff (204.20, 2026-12-15).** `dotsheet.py` excludes
   components below 9 px; it misses the 8-pixel dot under ⲡ at x901/y1118 and pairs the next
   detected dot at x918 under ⲟ with ⲡ. Decided: on a count mismatch, check dots at 8× and assign
   them by letter columns before accepting contact-sheet labels; here the points are under ⲛ
   (x603), ⲡ (x901) and ⲟ (x918).
64. **A dotted ϣ and an invented letter caught only by the checks (2026-12-24, 214.3, 214.11).** The lower-zone sheet at 2.4× did not show the small round
   dot in the lower bowl of the first ϣ of ⲉ̣ϣ̣ⲁⲓ̈ϣⲧⲁⲣⲧⲣ (x554–557, rows 404–406); a reconcile flag at x554 and an 8× zoom beside the undotted ϣ of the same
   word on l. 15 found it (§3.25). On 214.11 ⲛⲃⲁⲗ was drafted ⲛⲛⲃⲁⲗ after ϫⲛ̄; the word check (four ink columns) caught it before the commit (§3.52).
   Decided: no change of method — every reconcile flag that falls inside a ϣ is zoomed at 8× before it is written off as a tail or a foot, and the word check
   runs before the first compile on every page, as §3.47/§3.49 require.
65. **The last line dropped by a band list numbered one short (2026-12-24, 219.34).** 219 opens with a chapter numeral and a two-line title that
   `bands` merges into one band; the band y-values were numbered from l. 1 without that merge in mind, the draft stopped at l. 33 and the print
   preview showed the scan's l. 34 with no row beside it. §3.55 asks for the last margin numeral to be compared with the draft before compiling; it
   was skipped because the bands "ran out". Decided: on every page with a merged title band, the line y-values are re-numbered against the margin
   numerals of the last two lines (a zoom on x 470–510) before the last sheet is made.
66. **A footnote whose last word is turned over to the next footnote line (2026-12-24, 224.23).** The footnote crop of 224 began at x440 and cut the
   turned-over start of the second footnote line, so "23 Lies ⲙⲛⲧⲥⲱⲣⲙⲉ" was first read "Lies ⲧⲥⲱⲣⲙⲉ"; the print preview's footnote block showed the whole word.
   Decided: the footnote block is cropped over the full width of the page (x 380–1420) on every footnote line, and every `app` reading is compared once more with
   the footnote block of the preview before the review image (extends §3.44).
67. **Three letters misread on clear 4× strips, caught by the word check (2026-12-25, 227.12, 228.28, 229.22).** ⲛ̄ⲥⲉⲱⲥⲕ was drafted ⲛ̄ⲥⲉϣⲱⲥⲕ, ϩⲁⲡⲥ̀ as ϩⲁⲡⲧⲥ̀ and the line-end
   ⲙⲙⲏ as ⲙⲏⲏ; each word had one letter more or a different letter than its glyph columns, and a 6× zoom settled it before the commit. Decided: no change of method —
   the word check of §3.47/§3.49 runs before the first compile on every page, and on a page whose text column starts left of x505 (229: x485) the first word of
   every line is counted by hand, because the check's window cuts its first letter.
68. **A letter at the edge of a sheet strip counted as a dot (2026-12-25, 233.16).** The iota of ⲓϫⲛ̄ (x1180–1183) stood just right of the middle
   4× strip's edge (x1100) and among three illegible dots; it was first drafted as a fourth dot. Reconcile (reading 4, image 3) and a pixel map caught it before
   the commit. Decided: a dot run that ends within 100 px of a strip edge is counted from the `dots` x-positions, and each blob is checked for height (a dot is
   ≤ 5 rows, a letter stem spans the x-height) before the line is written (extends §3.23).
69. **A numeral bar outside the crop (2026-12-26, 239.3).** The centred numeral of kephalaion 94 was first drafted as ϥⲇ without a bar: its bar
   (x872–913, rows 392–394) stands 12 rows above the letters, and the crop of the opening began at row 395. The tall-letter tile sheet showed it before
   the commit. Decided: the zoom of a chapter opening starts at least 30 rows above the centred numeral's letters (and above the margin numerals),
   and every numeral without a bar is checked on a pixel map of the 30 rows above it before it is written without one.
---

## 4. Encoding conventions decided so far

- Orphan `]` (opener not on the line, none at end of previous line): preceding dots illegible, `]` → `‡`, note.
- Cross-line bracket (`[` at end of line N, `]` on line N+1): close at the end of N if N has dots inside;
  reopen on N+1 as a lost gap; note (category `bracket`) on both lines.
- Unclosed `[` followed by dots to the line end → close at the line end, note (`bracket`).
- **Editors' German (since 2026-11-14): structure, not prose.** Every formula is looked up in
  `data/kephalaia/editorial_vocabulary.json` (new formula → add an entry with meaning and judgement first).
  In the text: `⁅=ID⁆` / `⁅=ID:line⁆`, one per line even under a brace → `<gap … ana="#ed.ID">`. Bare `[` →
  `[⁅=open-bracket⁆]`, `[ ]` → `[⁅=uncounted⁆]`, `[?` → `[⁅=open-bracket-query⁆]`. Footnotes → `app` rows
  (`<listApp>`), typed by the vocabulary. Commentary rows carry a category (bracket · print · layout · reading · source).
  `validate.py` refuses free-text inline notes, unknown ids and uncategorised commentary.
- Judgements fixed in the vocabulary: abrasion or destruction named → lost; smearing, illegible, traces, not read →
  illegible; inside printed brackets → lost (the bracket wins over the word, e.g. 21.4 traces in brackets).
  A bare `[` at a line start beside a braced statement (21.8–11) = lost beginning + the statement for the rest.
- Large middle dot printed in the text (29.26 "ⲁⲧⲡⲉ • ⲉϥⲙⲟⲩⲣ") → `·` (g type middot) + layout note (see §7).
- Bracket printed after a letter with no opener (28.22 dots, 29.28 "ⲡ]") → `‡` after the dots/letter, note `bracket`;
  the letter before it is encoded as read.
- Unclosed `[` followed by letters and dots (28.31, 28.33) → the letters go into the restoration, closed at line end.
- `[x?]` inside a longer restoration (27.12 "[ⲥⲙⲟⲥ ⲉⲧⲧⲏⲧ? ⲡⲥⲁ]") → split into `[…(?)][…]`, note `bracket`.
- `[[x]]` with "auspunktiert" (15.16) is the scribe's deletion → `⟦x⟧` (del rend=expunction), not `{x}`.
- Parenthesised letters inside a restoration (e.g. [ⲟⲥ ⲁⲧ(ⲣ)ⲟⲩ]) → restoration without parentheses + note.
- Framed page number: bar above and below is the frame, not a stroke (note on l. 1). The tool always places
  its zone at the right, also on even pages where it is printed at the left.
- `ⲱ über der Zeile` (019 l. 29) → `\ⲱ/` + apparatus `added-above`.

- Deletion point named in a footnote ("Tilgungspunkt", 33.12) → `⟦x⟧` + apparatus `expunged`, although no double
  brackets are printed; a `print` note gives the dot's position. "anscheinend getilgt" (33.22) → the letter stays as
  printed; apparatus `expunged` only, the doubt in the note.
- Footnote formulas decided 2026-11-14 (now in the vocabulary as German variants of existing ids, so no page changes):
  "vollständig zerstört" (28.24) → `destroyed`; "Kaum …" (29.13) and "korrigiert; gemeint ist …" (34.8) →
  `app.conjecture` with the wording and its strength in the note.
- **Every printed mark that is not a letter is encoded where it stands as a sign** (decided 2026-11-15, replacing the
  earlier "note only" rule): colon `⁚` (30.11, 36.26), point `∙` (34.12), apostrophe `ʼ` (27.1), cross `†` (39.19),
  block `▪` (31.28, 33.20), large middle dot `·` (29.26). Spacing as printed (a colon closer than a word space is written
  without a space). A shape that fits none of these gets a new type in `model.SIGNS` and `decompile.SIGNS` and a row in
  §7 — never a note only, so that `signs.py` finds every occurrence. The note keeps the position and measurements.
  Reconcile may flag a sign below line centre; that is expected.
- Unclosed `[` followed by a dot run and then extant text (letters with their own sublinear dots, or the line's ordinary
  text; 35.31, 39.32) → the gap is closed after the last dot, note `bracket`. (Contrast 28.31/28.33, where the letters
  after the bracket are restorations.)
- A nomen-sacrum overline printed displaced onto the preceding word (35.13: bar over ⲡⲉ, ⲓⲏⲥ bare) is encoded as printed,
  with a `print` note giving the measured extent.
- A free-standing printed cross (39.19: equal arms, 23 px wide against 17 px for ϯ, after a 64 px blank at the line end)
  is a sign, not the letter ϯ: not encoded in the text; `layout` note with its position.
- Footnote formulas decided 2026-11-15 (vocabulary variants, ids unchanged): "x sic für y" (39.5) → «x» in the text +
  `app.sic` with y as reading; "x sic, lies y" (39.7) → `app.correction`, the correction in the text, "sic" in the note;
  "lies …? oder …?" with a question mark (39.24) → `app.conjecture`, nothing changed in the text, every form a reading.
- "leer" inside a line (39.7, 39.24) → `vac.` at its place, like "leer" at a line end.
- Chapter-opening marginal numerals are attached to the line their glyph stands level with (34.15), or, when they stand
  between two lines, to the upper one (30.14).
- Decided 2026-11-15 (pages 040–044):
  - The framed page number printed inside restoration brackets ([ⲙⲅ] 43, [ⲙⲇ] 44) is encoded as a restoration without
    strokes; the bars are the frame.
  - One printed bracket pair that holds more than the encoder can express in one restoration is split, with a `bracket`
    note: an empty stretch followed by restored letters "[ blank ϣⲱ]" (41.31) → `[⁅=uncounted⁆][ϣⲱ]`; restored letters
    followed by an empty stretch "[ⲣⲱⲙⲉ blank]" (43.35) → `[ⲣⲱⲙⲉ ⁅=uncounted⁆]`; an unmarked blank inside one restoration
    (43.34) → `[ⲓ̈ⲧ] % [ⲧⲁⲣⲭⲏ …]`.
  - An unclosed `[` with restored letters followed by an editors' statement (44.5 "ⲧ[ⲛⲁϭ Rest zerstört") → the restoration
    and the statement both inside the bracket, closed at the line end; the bracket makes the reason lost.
  - A footnote correction whose supplied letter carries a diaeresis the printed letters lack (43.24 "Lies ϣⲃⲓ̈ⲁ⟨ⲓ̈⟩ⲧ") → the
    supplied letter takes the footnote's form, the printed letters stay as printed; the difference goes in the app note.
  - A footnote that confirms a reading and calls it unintelligible ("scheint so dazustehen (unverständlich)", 44.21) is a
    `sic`: «x» around the lemma letters only, even inside a longer word (ⲙⲙⲛ̄ⲧ«ⲡⲁⲣⲁⲡⲉϩⲟⲩⲧ»).
  - Vocabulary variants added (ids unchanged): "klein über der Zeile" and "anscheinend über der Zeile" → `added-above`;
    "für … ist der Raum zu knapp" and "Die Spuren passen nicht zu" → `rejected`; "sic mit …" and "scheint so dazustehen
    (unverständlich)" → `sic`; "Rest zerstört" → `destroyed`. New id `illegible-abraded` for "unlesbar (abgerieben)"
    (44.31): abrasion named, so lost.
- Decided 2026-11-15 (pages 045–050):
  - Braced "bis auf geringe Spuren zerstört" (45.20–24) → `⁅=destroyed-traces:line⁆` on every line; "bis auf ganz geringe
    Spuren zerstört" (46.21–24) → `destroyed-traces-faint`. Destruction is named, so both are lost (new vocabulary ids).
    "nur geringe Spuren" (47.6) → `traces`. "die Spuren scheinen nicht recht zu x zu passen" (45.28) → `app.rejected`.
  - A restored letter printed after a braced statement on the same line (45.24 "[ⲙ̄]") → the statement, then the restoration.
  - An opening bracket before an enlarged letter with no closing bracket, followed by an extant dotted letter and a second
    opening bracket (45.26 "[Ⲡⲙ̣ⲁϩ[ⲥⲛⲉⲩ") → the first bracket is closed after the enlarged letter (`[^ⲡ]ⲙ_ⲁϩ[…]`), `bracket` note.
  - An editors' statement at a line start followed by an unpaired `]` and extant text (48.30 "unlesbar ]ⲙ̣ⲡⲕⲉⲕⲉ") →
    `⁅=ID⁆ ‡text`: the statement covers what precedes the bracket.
  - A single dot on the baseline after the last word, spaced like the illegible dots of the same line (45.33 "ⲡⲉ .") → one
    illegible letter, not a `point` sign.
  - A single-letter stroke that covers just under half of its only letter (46.15 ⲙ 48 %) is encoded on that letter, like
    §3.17: a printed stroke is never dropped; the % goes in the `print` note.
  - A nomen-sacrum bar over ⲡⲛⲁ that starts on the second ⲡ of ⲙⲡⲡⲛⲁ (50.23, 50.26: first ⲡ 0 %) → encoded on ⲡⲛⲁ only.
  - A footnote "x über der Zeile" where the edition prints x in the line (48.20 ⲡⲙⲟⲩ) → `\x/` + `app.added-above`, as 019.29.

- Decided 2026-11-16 (pages 051–055):
  - A dittography that runs over a line end (51.30 ϩⲁⲓⲛⲉ + 51.31 [ⲙⲉⲛ ⲛ]ϩⲏⲧ[ⲟⲩ]) is encoded as `{…}` on each line separately; a printed
    bracket that spans the end of the surplus is split at it (51.31 `{[ⲙⲉⲛ ⲛ]ϩⲏⲧ_[ⲟⲩ]} [ϩ]ⲁ…`), `bracket` note.
  - "Lies x" that only adds letters → `⟨⟩` in the text (51.26, 54.25). "Lies x statt y" where x only removes something printed
    (51.31: ⲙⲉⲛ for ⲙⲉⲛ̄, a stroke) → the text stays as printed; `app.correction` with the corrected form as reading.
  - New vocabulary ids: "auf Rasur" → `app.erasure` (51.10), "klein" without "über der Zeile" → `app.written-small` (51.14); both
    leave the text as printed. Variants: "oberhalb der Zeile" → `added-above` (52.16, 53.5); "Erg. vorher", "Auch … möglich",
    "Oder", "Lies vielleicht", "x von y, vielleicht z" → `conjecture`, nothing changed in the text (51.1, 52.33, 54.23, 53.21).
  - A raised thick vertical mark after a letter, from above the x-height to mid-letter (54.10 [ϩʼⲣⲉⲧⲟⲩ], 7 px wide), is an
    apostrophe sign like 27.1 and 52.20, also inside a restoration.
  - Two separate bars over ⲙⲛⲛ (54.20: one over ⲙⲛ, one over the second ⲛ) → `ⲙ+ⲛ+ⲛ-`, each bar decided on its own.
  - A large round point at mid-height between words, or after the last word before "leer" (51.14, 52.12, 52.19), → middle dot `·`.
  - An enlarged initial with a sublinear dot (55.19) → `^ⲡ_`; a two-legged enlarged ⲡ is one letter, however wide (8×).
  - A line of dots printed below the last numbered text line, with its own margin numeral (55.34), is a text line of
    illegible dots.

- Decided 2026-11-17 (pages 056–060):
  - Dots and restored letters inside one printed bracket pair ("[. . . . ϫ]", "[. . . . . ⲁ]", "[ⲛϩ . . . . ⲉ]", "ϩ[. . . . . .
    ⲡϣⲁⲣⲡ ⲛ̄]") → one restoration that holds the dots (`[....ϫ]`), `bracket` note (58.14, 59.5, 59.6, 59.18, 59.30, 60.31).
  - Letters printed before an unpaired `]` that the editors evidently restore ("ⲉⲕ]ⲗⲉⲕⲧⲟⲥ" 60.9, "ⲟⲩ]ϩ" 60.10, "ⲧ]ⲏⲣⲥ" 59.25) are
    encoded as read, as 29.28; the note says they look restored. A page whose left half is lost and marked by closing
    brackets only (60.2–12) is encoded line by line with `‡`.
  - A footnote printed after a dash with no line number of its own (57: "— Viell. am Ende …"; 60: "— oder ⲛⲟⲩ[ϭⲁⲙ]") is assigned
    by content to the one line whose text it fits (57.11, 60.30), `printed=N` with the preceding number, and the note says so.
  - Footnote numbers one line lower than the margin numerals on a page whose l. 1 is the chapter numeral (058: "17" = l. 18,
    "22" = l. 23, "25" = l. 26, "28" = l. 29) → `printed=N` on each row (§3.11); the shift is checked on every footnote.
  - "Lies x st. y" where x only adds a letter (59.9 ϣⲟⲩϣⲟⲩ for ϣⲟⲩϣⲟ) → `⟨ⲩ⟩` in the text, `app.correction`; "Lies x" that adds an
    article before the printed word (57.22, 59.3 ⲡⲁⲡⲙⲁϩϣⲁⲙⲧ) → `⟨ⲡⲁ⟩` before it.
  - "x [y]z fraglich" (58.23) → `app.conjecture` (vocabulary variant "… fraglich"), nothing changed in the text.
  - A small round point at the top of the x-height right after a letter, before a word space (58.29 ⲛⲉⲩ˙ ⲁⲃⲁⲗ, area 6) is a new sign
    type `high-point` (`˙`), not `point` (at or below line centre) and not a middle dot (large, mid-height, spaced like a word).
  - A dot under an enlarged initial (56.7 ⲡ̣, 56.30 ⲧ̣) → `^x_`, as 55.19, also when it lies below the zone where reconcile looks.

- Decided 2026-11-18 (pages 061–065):
  - A footnote on the state of a region of the page ("Die linke Hälfte der Seite stark abgerieben", 62.1) → `app.page-condition`
    (new id) at the line it is attached to, no lemma, no reading; the text keeps what is printed, nothing is turned into gaps.
  - "[ wohl leer ]" (64.32): an editors' statement inside brackets → `[⁅=blank-probable⁆]` (new id, reason lost: the brackets win;
    the editors think it was blank). Not `vac.`, because the blank is not seen.
  - "x wie im Boh." (64.22) → `app.parallel` (vocabulary variant), lemma the printed words, no reading.
  - A nomen-sacrum bar over ⲓⲏⲥ that starts on ⲏ (61.17: ⲓ about 25 %; 61.27, 64.2: restored ⲓ 0 %) → encoded on ⲏⲥ only, as printed
    (35.13, 50.23); the measured extent goes in the `print` note.
  - The end mark `:—` printed in the middle of a kephalaion, before a new section with an enlarged initial (64.1) → `§`
    (dicolon-dash) where it stands, like at a chapter end (183.9).
  - A printed mark of two ascending loops joined at the foot under a bar, after the last word (62.27) → new sign type `loop-mark`
    (`∾`) in `model.SIGNS`/`decompile.SIGNS`, skill table and §7.
  - "[ blank ]" at a line start followed by dots and text (65.22, 65.23) → `[⁅=uncounted⁆]`, as `[ ]` elsewhere.
  - A stroke over ⲙⲛ that covers ⲙ by exactly 50 % on the x-height band (65.29: ⲙ 50 %, ⲛ 57 %) → on both (the rule is ≥ 50 %).
  - A ⲡⲛⲁϭ ("the great") is never given a nomen-sacrum bar unless one is printed (61.29, 65.17): the bar is read, not inferred.
  - Dots printed closer than usual inside a bracket (63.8: six dots at about 20 px pitch) are counted as printed; the pitch goes
    in the note.


- Decided 2026-11-19 (pages 066–070):
  - An unclosed `[` with a restored letter and dots, followed by extant text on the same line (66.5 "ⲉⲧⲁⲛ̣[ϩ . . . . . ϩⲱϥ") → one
    restoration closed after the last dot (35.31 with 58.14). An unclosed `[` with restored letters and dots followed by extant letters
    and a second `[` (70.13 "[ⲧⲏⲥ . . . . . ⲟⲩⲭⲣⲟ[ⲛⲟⲥ]") → the first restoration is closed after the last dot (as 45.26).
  - A short arched stroke standing alone over ϥ (66.8 ⲉ]ⲧϥ̄ϣⲟⲟⲡ, 8×) is a stroke and is encoded on ϥ; an oblique stroke over ⲗ
    (70.19, 70.24, 70.26 ⲛⲗ̀ⲗⲟⲗⲉ, ⲁⲛⲃⲗ̀ⲃⲓⲗⲉ) is encoded like the oblique strokes over ⲥ and ϩ (`ⲗ'`).
  - A ϯ at the start of a line in ekthesis whose height is ordinary and only its cross-bar long (67.11) is not an enlarged letter.
  - Unmarked blanks: a blank of 40 px or more (about twice an ordinary word space of 18–23 px) is `%` (67.18: 76 px, 67.20: 41 px); a
    blank below 40 px is an ordinary word space (68.17: 31 px). The width goes in the `layout` note.
  - A small solid block standing in a row of dots where a dot would be (68.4, before ⲙⲙⲁϥ) → block sign `▪` (31.28).
  - Two closing brackets for one opener (68.6 "[ϩⲙ̄ ⲡ]ⲕⲟⲥⲙ]ⲟⲥ") → the first closes the restoration, the second is an unpaired `‡`; encoded
    as printed with a `bracket` note.
  - A sublinear dot printed at the foot of the stem of ⲫ, right of it (68.7), belongs to ⲫ (as the ⲣ dot of 41.11).
  - "x Qual. zu y" (68.25) → `app.grammar` (new vocabulary id): the editors explain a form without doubting it; text unchanged.
  - A chapter numeral standing centred between two margin numerals with no text on either line (70.8–9) → the numeral on the upper
    line (30.14) and the other line encoded as `vac.` with a `layout` note. A bar printed below a chapter numeral (centred or marginal)
    is a frame line and is not encoded; the bar above stays the numeral's stroke, as on every chapter numeral (70.8, 70.10).
  - An enlarged letter at a line end (70.14 Ⲛ̄[ⲧⲁ], 28 px high against 14 px) → `^ⲛ-`, encoded as printed.
  - A dot under ϯ, separate from its foot (70.28), is a sublinear dot of ϯ.

- Decided 2026-11-20 (pages 071–075):
  - An enlarged letter with a stroke at a line end, after an unmarked blank, that begins the first word of the next line (71.14 "% Ⲛ̄" →
    l. 15 Ⲛ̄ⲧ[ⲁϥ]) → `% ^ⲛ-` where it stands (70.14); the word is not joined across the line.
  - A small solid block at the start of the text column before a word (73.3), or standing at the dot pitch in a row of dots before a word
    (75.8, printed with a darker frame and a lighter centre) → block sign `▪` (68.4), not a letter and not a dot.
  - "Lies x" or "Lies x statt y" where x removes printed letters (73.29 ⲛⲛⲁⲡⲟⲥⲧⲟ → ⲛⲁⲡⲟⲥⲧⲟⲗⲟⲥ; 73.18 ϩⲓϫⲉⲛ → ϩⲓϫⲛ̄) → the text stays as printed;
    `app.correction` with the corrected form as reading (extends 51.31 from a stroke to letters).
  - "Über dem x noch ein y" (75.9: an ⲛ above an ⲉ) when the line holds several x and the footnote does not say which → the text stays as
    printed; `app.added-above` with lemma x and reading y, the ambiguity in the note (vocabulary variant, `b54413c`). Where the footnote
    names the place ("ⲡⲙⲁ, ⲙ üb. d. Zeile", 71.30) the letter is encoded `\x/` as before (48.20).
  - One footnote with two statements ("Lies ⲥϩⲛⲏⲩⲧ, Qual. von ⲥⲁϩⲛⲉ", 72.29) → two app rows on the same line, one per id (`correction`,
    `grammar`); "Qual. von" is a variant of `grammar`.
  - An enlarged initial that the editors restore inside the bracket at a line start ([Ⲡⲙⲁϩⲥⲛⲉⲩ …] 75.13, 75.20, 75.24, 75.32; [Ⲧϩⲉ …] 72.7;
    [Ⲉⲣ]ϣⲁⲛ 74.7) → `[^x…]`, and the line is in ekthesis when its bracket stands left of the text column.
  - A stroke over a ⲛⲛ / ⲙⲛ / ⲛϥ pair measured at exactly 50 % on one letter (72.29 ⲛ 50 %, 75.34 ⲙ 50 %) → on both (65.29).

- Decided 2026-11-21 (pages 076–080):
  - A printed sign standing inside a lacuna between its dots (76.9: a raised vertical mark after the first dot of "ⲉⲧⲁ[. ʼ. . . . .]") →
    the sign is encoded where it stands, inside the restoration (`[.ʼ.....]`).
  - "Überschrift ganz verwischt" centred in the two title lines (76.16–17) → `⁅=smeared-wholly:line⁆` on each title line (new vocabulary
    id `smeared-wholly`, "ganz verwischt": illegible).
  - The blank before an enlarged letter is measured over the full letter height (crossbar included), not only the x-height band; ≥ 40 px
    → `%` (76.31: 55 px; 78.25: 55 px); below 40 px an ordinary space (76.23, 77.34, 78.11).
  - A separate short bar over a final ϥ (76.35, 77.5, 77.18, 78.2) is a stroke on ϥ (`ϥ-`), like the arched stroke of 66.8.
  - A small round point standing alone at mid-height in a word space (77.31, area 6 at grey < 170) is a middle dot `·` whatever its size;
    the size goes in the note.
  - A bar running obliquely down to the right over ⲡ (78.33 [ⲡ̀ϭⲱⲛⲧ]) → oblique stroke `ⲡ'`, like ⲥ, ϩ and ⲗ (70.19).
  - A "(?)" printed after a word whose only uncertain part is a restoration (79.1 "[ⲛϣ]ⲧⲉⲕⲟ(?)") → the doubt goes on the restoration,
    `[ⲛϣ(?)]ⲧⲉⲕⲟ`.
  - A round dot centred between the legs below an enlarged Ⲡ (80.5, area 4; 80.25, area 10) → `^ⲡ_` (55.19), also when it is small.
  - Two bars over one group (80.22 ⲛ̄ⲓ̈ⲏⲥ: a long bar over ⲛⲓⲏⲥ and a short bar under it over ⲛ alone) → the long bar is encoded by the
    ≥ 50 % rule on every letter it covers (ⲛ 85 %); the second bar over ⲛ cannot be a second stroke on one letter and is recorded in the
    `print` note.
  - A bare `[` at a line end with no closer on the next line, which opens with illegible dots (80.22) → `[⁅=open-bracket⁆]` (75.13).
  - A line whose word spaces are set tight (79.22: 11–16 px) keeps the printed word division; `spaces` (≥ 14 px) is explained by the widths.
  - Footnote formulas (vocabulary variants, `1e8247c`): "Bedeutung von … unbekannt" and "unbekannt" → `app.sic` (76.9, as 31.7);
    "Lies wohl" → `app.conjecture` (76.33, text unchanged); "oder … zu erg." → `app.conjecture` (78.4, existing "… oder …").
  - "Lies x" where x removes a printed letter (77.9 ⲛⲛⲣⲣⲟ → ⲛⲣⲣⲟ, 78.21 ⲁⲩⲡⲡⲗⲁⲥⲥⲉ → ⲁⲩⲡⲗⲁⲥⲥⲉ, 80.24 ⲛⲉⲧⲧϭⲣⲁⲓⲧ → ⲛⲉⲧϭⲣⲁⲓⲧ) → text as printed,
    `app.correction` (73.29); "Lies x" adding a letter with its stroke (80.18 ⲛ̄ⲕⲣⲓⲧⲏⲥ) → `⟨ⲛ-⟩` in the text.

- Decided 2026-11-22 (pages 081–085):
  - "Lies x oder y" without a question mark (81.24) → `app.conjecture` with both forms as readings, text unchanged (39.24; vocabulary
    variant `5af5d7b`).
  - "Über x zwischen den Zeilen: y" (82.25), words added between the lines whose place in the text is not named → text unchanged,
    `app.added-above` with x as lemma and y as reading (75.9; vocabulary variant `5af5d7b`). Where the footnote names the place inside one
    word ("ϩⲟⲩⲓⲧⲉ, ⲟⲩ oberhalb der Zeile" 84.4; "In ⲉϥⲥⲁⲡⲥ über der Zeile ⲡ" 85.8) → `\x/` (48.20).
  - A short oblique stroke over ϥ (81.15, 84.28, 84.29) or a tick over ⲁ (82.12) → oblique stroke `x'`, like ⲥ, ϩ, ⲗ, ⲡ (70.19, 78.33).
  - Two bars over ⲛⲓⲏⲥ, one over ⲛ and one over ⲏⲥ with ⲓ bare (82.33) → `ⲛ-ⲓⲏ+ⲥ+`, each bar on the letters it covers.
  - Two opening brackets at a line end with no closer (84.17 "[ϩⲛ̄[") → `[ϩⲛ- ⁅=open-bracket⁆]`: one restoration closed at the line end that
    holds the second, bare bracket (44.5, 80.22); the space keeps the stroke apart from the token.
  - A word turned over into a line of its own at the right, with its own margin numeral (85.35 ⲙ̄ⲡⲣⲓⲉ) → a text line (55.34), `layout` note.
  - Unmarked blanks before the closing ornament of a title line follow the 40 px rule (84.6: 133 px, 84.7: 98 px, 85.21: 50 px → `%`).
  - A blank of 34–37 px before an enlarged letter in the line (82.29 Ϣⲁⲙⲧ, 82.34) is an ordinary space (76.31).

- Decided 2026-11-25 (pages 086–090):
  - A line that holds only a centred kephalaion numeral while that kephalaion is already in progress, with no title after it (88.34: ⲗⲋ after
    kephalaion 36 opened at 87.30) → a `number` line without `kephalaion=N`, so no new milestone; `layout` note.
  - A kephalaion numeral printed as line 1 right below the running title (89.1) is the chapter opening; a footnote "Die Zahl steht über x"
    → `app.number-position` (new id): lemma the numeral, reading x, text unchanged.
  - "Am Rande klein nachgetragen ein Satz …, aber nicht lesbar" (87.4) → `app.margin-addition` (new id), no lemma and no reading.
  - Margin numerals of a chapter opening are compared with each other and with the title lines on a 2× zoom of the whole opening, not from
    per-side column extents. 87.31/32 was first encoded with the left numeral on l. 31 and the right one on l. 32; the user pointed out that
    both stand between the two title lines at the same height, as everywhere else, so both go on l. 31 (30.14; corrected in `5861df0`).
    `render_print.py` keeps the guard for a line with one side only (`970e4ef`), which that misreading had exposed.
  - A "(?)" printed after a word whose restoration holds dots and letters (89.12 "[. . . ⲥⲱ]ⲧⲙⲉ (?)") → the doubt goes on that restoration,
    `[.........ⲥⲱ(?)]ⲧⲙⲉ` (79.1 with 58.14).
  - "Lies x" where x replaces a printed letter (89.5 ⲛϣⲁⲣⲡ → ⲧϣⲁⲣⲡ) → text as printed, `app.correction` (73.29).
  - Vocabulary variants (`05bc744`, ids unchanged): "In x steht y über der Linie" → `added-above`, `\y/` (90.3); "Hinter x klein über der
    Zeile: y" → `added-above`, text unchanged (90.17, as 82.25); "Von x nur ganz unsichere Spuren" → `uncertain-strongly` (90.15); "(Anfang) x
    nur unsichere Spuren" → `uncertain` (90.19).
  - A raised comma-shaped mark after a final ⲧ, above the x-height (90.4 ⲛ̄ⲕⲧⲟⲩⲛⲟⲩⲓ̈ⲉⲧʼ) → apostrophe sign (27.1).

- Decided 2026-11-26 (pages 091–095):
  - "Rechte Hälfte der Seite stark abgerieben" (91, unnumbered) → `app.page-condition` at l. 1 (62.1; vocabulary variant `41ab7ed`).
  - "x in y übergeschrieben" (92.2 ⲛ in ⲁⲛ) → `\x/` at its place + `app.added-above` (vocabulary variant `5f50928`).
  - "x, lies y, z durch Punkt oben getilgt" (92.5: ⲕⲱⲛ, lies ⲕⲱ) → `⟦z⟧` on the letter the edition prints, here the first ⲛ of ⲛⲛϩⲏⲧⲟⲩ, although no point
    and no double brackets are printed (33.12; vocabulary variant `5f50928`).
  - "Ende ursprünglich x" (94.10) → new id `app.original-reading`: the scribe's earlier form; text as printed, lemma the printed words, reading x (`afbcf57`).
  - "x statt y" without "Lies" (94.12 ⲛ̄ⲛ̣ⲉⲩ statt ⲁⲛⲉⲩ) → `«x»` + `app.sic` with y as reading, as "x sic für y" (39.5; `afbcf57`).
  - A short oblique tick over the upper arm of ⲕ, apart from the letter (94.18 ϥⲥⲁⲃⲕ̀) → oblique stroke `ⲕ'` (82.12).
  - A queried restoration and a dot run with a restored letter in one bracket pair (95.14 "[ⲣⲁ(?) . . . . . . ⲥ]") → `[ⲣⲁ(?)] [......ⲥ]` (27.12 with 58.14).
  - A "(?)" printed after an extant word (no restoration) whose doubt a footnote states (95.32 ϣⲁⲩⲣ̄ϭⲁϫⲏ(?), "Lesung … sehr unsicher") → no sign and no
    change in the text; the apparatus row (`uncertain-strongly`) carries it and its note says the "(?)" is printed.
  - "der 2. Buchst. ganz unsicher; sonst x" (95.18) → one `app.uncertain-strongly` row with x as reading.
  - An enlarged initial in mid-line after an ordinary word space (93.10 Ⲡⲉⲧⲟ, 30 px) opens a section with no `%` (76.31).

- Decided 2026-11-27 (pages 096–100):
  - "Es müßte lauten: x" (97.2, a rewording over three lines) → `app.conjecture` with x as reading, text unchanged (vocabulary variant `ec6ed70`).
  - "Über x etwas übergeschrieben" (98.8) → `app.added-above` with x as lemma and no reading, text unchanged (as 20.25; vocabulary variant `82f0548`).
  - A footnote "x, y über der Zeile" whose lemma x is shorter than the printed word and holds one y (100.25 "ⲛϩⲁⲙⲧ, ⲛ" for ⲉⲩⲛⲛϩⲁⲙⲧ) → `\y/` on the y that
    the lemma begins or contains (here the second ⲛ, before ϩ).
  - A short oblique stroke over ϫ (97.29 [ⲣ]ϫ̣̀, 98.18 ⲛϥⲡⲱⲣϫ̀) → oblique stroke `ϫ'`, like ⲥ, ϩ, ⲗ, ⲡ, ϥ, ⲁ, ⲕ.
  - ⲍ is read where the letter has a flat top bar and a zigzag body with a tail (99.19, 23, 30 ⲧⲍⲱⲛⲏ), decided at 8× against ϩ on the same line.
  - A bar over ⲛϥ / ⲙⲛ / ⲛⲛ / ⲧϥ printed over the join (096 throughout): each letter is measured on the pixel row; both ≥ 50 % → both (96.20, 99.9);
    one below 50 % → the other only (96.27 ϥ, 96.2 ⲛ). No change to §3.17.

- Decided 2026-11-28 (pages 101–105):
  - A grey filled box where the sense calls for a letter (101.9 at a line start before ϩⲙ, 101.30 at a line end after ⲁⲛⲁⲕ; both where ⲉ is expected) is a block `▪`
    when its pixel rows at grey < 95–110 show only a darker frame and no letter strokes (§3.39); one that shows the legs and diagonal of a letter is that letter
    (103.18 line-end ⲛ, as 95.23). The sense is never used to turn a block into a letter.
  - A ϯ standing alone between two words, 16–17 px wide like the page's ϯ (101.21 ⲛⲁⲡⲟⲥⲧⲟⲗⲟⲥ ϯ ⲟⲩ, 103.31 ⲛⲧⲛⲁϭ ϯ ⲏⲡⲉ), is the letter ϯ, not the cross sign (39.19, 23 px).
  - The end mark `:—` at the end of a kephalaion (102.12, end of 38) → `§` (183.9).
  - "leer" printed inside one restoration between restored words (102.36 "ⲛ̣[ϣⲏⲣⲉ leer ⲡϣⲁⲣⲡ ⲙ̄ⲙⲟⲩ]") → `⁅=blank-probable⁆` inside the restoration (vocabulary variant
    `47e11e0`), not `vac.`.
  - A thick bar raised 10–12 px above a line-end letter (103.3 ⲡⲁⲅⲱ̄, 105.26 ⲛⲛϩⲓⲕⲱ̄) is a supralinear stroke on that letter by the ≥ 50 % rule; the height and thickness
    go in the `print` note. A thick bar in the interline over the first letters of a line (105.6 ⲥ̄ⲗ̄ϭⲉ, 13 px above the x-height) is encoded the same way (§3.45).
  - "x kleiner geschrieben, wohl nachgetragen" (104.3 ⲛ̄ϥ) → `app.written-small`, text as printed (`60d3310`); "x y über der Zeile" for two whole words (104.6 ⲡⲉ ⲡⲙⲟⲩ)
    → `\x y/` (48.20); "In x steht y über der Zeile" (105.11) → `\y/` (90.3).
  - "x in Ligatur" (105.4, ⲥⲧⲁⲩ|ⲣⲉ over a line end) → new id `app.ligature`: lemma the printed word, no reading, text unchanged (`7b147ed`).
  - Letters standing alone between illegible dots (104.12 "[. . .] ⲙ . ⲗ̣ . .", 104.14 ". . . ϫ . ⲩ ⲙⲛ . . .") are written as separate tokens spaced as printed.
  - A dot printed square in a row of round dots, of the same size, darkness and pitch (104.35, 4×5 px), is an ordinary illegible dot, not a block (contrast 75.8, a block
    with a darker frame).
  - A letter printed with one side missing so that it looks like another shape (105.9 an ⲟ with its left arc unprinted, a reversed-ⲥ shape the font does not have) is
    encoded as the font's letter whose remaining strokes it shows, with a `print` note (§3.40); not as ⲥ.
  - The left marginal chapter numeral printed in restoration brackets (104.22 [ⲙ̄]) → `[ⲙ-]` in the margin row; the right one as printed.

- Decided 2026-11-30 (pages 106–110):
  - "x … ist wahrscheinlich Rest von y" (107.4: ϣ after ⲟⲩⲁⲓ̈ probably the remnant of ϣⲁ) → `app.conjecture` with y as reading, text unchanged (vocabulary variant
    `e5dbcb5`); in one footnote with "lies" → two rows on the same line, `correction` and `conjecture` (72.29).
  - An unclosed `[` followed only by "leer" to the line end (110.34 "ⲣⲁϫ [ leer") → `[⁅=blank-probable⁆]` closed at the line end (64.32, 102.36): the bracket makes it a
    loss, the "leer" says the editors think it was blank.
  - A block standing at the dot pitch in a row of dots is set off by a space before it, also inside a restoration (108.8 `[ⲛ.. ▪ ⲛⲉⲓ̈]`, 110.14 `..... ▪ ⲛ̄ⲥⲗⲟ`), as
    68.4 and 75.8.
  - A gap of 40 px or more inside a line of illegible dots (110.17: 44 px against a pitch of 20–27 px) is written as a word space between two dot runs, as printed.
  - "x, lies y" where y only removes a printed letter (107.4 ⲟⲩⲁⲓ̈ϣ → ⲟⲩⲁⲓ̈), "Lies x" replacing one letter (107.29 ⲧϣⲁⲣⲡ, 108.8 ⲉⲧⲁϥϭ, 108.20 ⲧⲉⲧⲁϥⲟⲩⲱⲛϩ) and
    "Statt x lies y" removing a letter (106.2 ϭⲓⲛⲃⲱⲗ) → text as printed, `app.correction` (73.29, 89.5); no new rule.
  - "x = y?" (110.8, 110.12 "ⲉⲣ = ⲉⲣⲉ?") → `app.conjecture` with y as reading, text unchanged; one footnote for two lines → one row on each line (vocabulary unchanged:
    a queried form is a conjecture, 39.24).


- Decided 2026-12-01 (pages 111–115):
  - "x, Ableitung von y?" (112.8) → `app.grammar` with y as reading, the query in the note, text unchanged (vocabulary variant `1c3523e`).
  - "Am Rande noch zu lesen x" (113.32) → `app.margin-addition`, no lemma, the legible words (with their dots) as the reading; the line unchanged
    (vocabulary variant `34e8196`).
  - A nomen-sacrum bar printed over a restoration bracket and the extant letters after it (113.30 [ⲡ]ⲛⲁ, bar 537–613 over all three) → the stroke is encoded on
    the restored letter as well (`[ⲡ+]ⲛ_+ⲁ_+`): the bar is printed, and the ≥ 50 % rule is applied to every letter under it, restored or not.
  - A footnote correction whose reading lacks a stroke the edition prints in the line (113.37 ⲛ̄ⲛⲥⲃⲧⲉⲩⲉ, bar over ⲃ in the text) → the text keeps the printed
    stroke; the app reading copies the footnote (43.24, §3.44).
  - "Lies anstatt x: y x" (114.20, a word added before x) → `⟨y⟩` as its own word before x, `app.correction` (59.3); vocabulary unchanged ("Lies").
  - A lone letter with stroke and sublinear dot at a line start, set off by a space from the next word (114.27 ⲣ̣̄ ⲁⲣⲭⲓⲍⲱⲅⲣⲁⲫⲟⲥ) is encoded as printed, as its own
    token; the word division is the edition's.
  - ⲝ is read where the letter has a curled top, a zigzag body and a foot stroke (115.18), ⲍ where it has a flat top bar (99.19); decided at 8× on the same page.
  - A raised comma after a word-final ⲟ (115.11 ⲟⲩⲱϣⲛϥⲧⲟʼ) is an apostrophe sign (90.4), as after ⲧ.
  - A footnote "x Dittographie — y … sinnlos, wohl Schreibfehler" on one line (111.9) → two app rows, `dittography` and `sic` (72.29).


- Decided 2026-12-02 (pages 116–120):
  - A footnote "x Dittographie" whose lemma quotes the first of two occurrences in one line, the second partly restored (116.27 "ϩⲛ̄ ⲧⲁⲣⲭⲟⲛⲧⲓⲕⲏ" → `{ϩ̄ⲛ̄ ⲧⲁⲣⲭⲟⲛⲧⲓⲕⲏ} ϩⲛ [ⲧⲁⲣⲭⲟⲛⲧ]ⲓⲕⲏ`), puts the surplus on the occurrence the lemma quotes (with its stroke); where both are printed alike
    (118.9 "ⲙ̄ⲡⲁⲓⲱⲛ ⲙ̄ⲡⲁⲓⲱⲛ") the second, the repetition, is the surplus (111.9).
  - A footnote that quotes a passage of another text in German translation with its source (117.5–9, an unpublished Sogdian fragment communicated by Henning) → one `app.parallel` row on
    the first line of the range, no lemma, no reading, the translation in English in the note; "vgl. p, l" after a correction (119.13) → a second `parallel` row on the same line (72.29) (vocabulary
    variants `08f78fc`, `416fb65`).
  - "Statt x lies y; y scheint über der Zeile nachgetragen zu sein" (117.22 ϩⲉ/ϩⲛ) → `app.correction` (text as printed, 106.2) and `app.added-above` with the printed word as lemma (75.9); "x im 1. y über
    der Zeile", "x in y über der Zeile" (118.30) → `\x/` at its place (48.20); "Steht x für y?" (118.30) → `app.conjecture` (110.8) (vocabulary variants `08f78fc`, `3c5dbe9`).
  - "leer?" printed in the line outside brackets (120.31) → new id `ed.blank-query` (`5dcacac`): an illegible stretch of unknown extent with cert=low, not `vac.`, because the editors doubt that it is blank.
  - "Lies x" that completes a word the page prints short (120.31 ⲛⲕⲟⲥ → ⲛⲕⲟⲥⲙⲟⲥ) → the added letters as `⟨⟩` at the word's end (51.26).
  - The end mark `:—` after the last word of a kephalaion with the colon 14 px after the letter (120.20) → `§` written without a space (102.12); 183.9 keeps its printed space.
  - A short oblique tick above ϣ, apart from the letter (116.33 ⲁⲡϣ̀ⲓⲭϩ) → oblique stroke `ϣ'` (82.12).
  - ⲭ is read where the two crossing strokes have no base stroke, ϫ where a base stroke is printed (116.18, 116.19; 117.3, 119.30), decided at 8× on the same page.
  - The restored letter inside brackets that carries a printed stroke (117.28 [ⲛ̄]ⲥⲉⲡⲁⲣϫⲟⲩ) → `[ⲛ-]` (as 113.30).
  - A bar over the third ϩⲛ of a line that reaches 50 % of ϩ at grey < 130 and covers ⲛ only with a pale tail (120.5) → ϩ only by the grey-130 rule; the tail goes in the note as a residual risk.

- Decided 2026-12-03 (pages 121–125):
  - "x plur. von y" (121.4) and "Das … begegnende x ist durch y in die beiden Bestandteile z und w zerlegt worden" (121.33) → `app.grammar` (vocabulary variants `1091ac6`); a "vgl." in the same footnote → a second row `parallel` (119.13).
  - "Besser x" (122.11) → `app.conjecture` with x (and its ⟨⟩) as reading, text unchanged (vocabulary variant `15213f4`).
  - "Das Ende von Zeile N nicht beschrieben" (124.2) → `vac.` at the line end and an `app.not-written` row (new id `9a9a1fe`): the blank is seen, like "leer".
  - A running title printed wholly inside one pair of restoration brackets (121, 124: "[> · ⲙ̄ⲡⲥⲁϩ · <]") → encoded as printed, ornaments inside the restoration.
  - A bar of ⲡⲛϫⲁⲓⲥ printed over ⲛ only (125.3, 125.33) → a stroke on ⲛ only; ⲡⲛϫⲁⲓⲥ printed with no bar (123.16, 123.25) → none (61.29: the bar is read, not inferred).
  - "Lies x" that adds a letter and divides the printed word differently (125.21 ⲙⲁⲕϭⲡⲟⲩⲙⲁⲓ̈ⲧ → ⲙⲁⲕϭⲛ ⲡⲟⲩⲙⲁⲓ̈ⲧ) → ⟨x⟩ inside the printed word; the printed word division is kept; "Lies x" that transposes two letters (123.25 ϩⲃ → ⲃϩ) → text as printed (89.5).
  - A small point standing alone in a word space at mid-height is a middle dot also when it is as pale as grey 162 (125.9; §3.48 applies "whatever its size or greyness"); the greyness goes in the note as a residual risk.
  - A sublinear dot of ⲣ printed as a round dot at the foot of the descender, set off by a paler row (123.12), is a dot of ⲣ (§3.18); compared on the pixel rows with an undotted ⲣ on the same page.
  - A last line of very pale dots below the text with its own margin numeral (124.32) → a text line of illegible dots (55.34), found with a dilated finder at grey < 185 and counted on two 4× halves (§3.27).

- Decided 2026-12-04 (pages 126–130):
  - "x, oberhalb von y wahrscheinlich z" (127.7: ⲙ̄ⲡϥⲧⲁⲓ̣ⲉ̣, ⲩ probably above ϥ) → `app.added-above` with y as lemma and z as reading, text unchanged (75.9; vocabulary variant `10f0ea7`). A footnote lemma that quotes dots the line does not print (127.7 ⲓ̣ⲉ̣, 8×) does not change the line; the difference goes in the note.
  - "Das zweite x in y über der Zeile" (129.27, the second ⲧ of ⲧⲛⲧⲁⲛⲧ) → `\x/` on that letter (48.20; vocabulary variant `1cebda2`).
  - A footnote numbered by the line where a word begins over a line end while its lemma is the restored part on the next line (129.19 "18 Nicht ⲃⲱⲗ" for ⲁ|[ⲃⲁ]ⲗ) → the row goes on the line of the lemma with `printed=N` (§3.11).
  - "Lies x" that only reorders printed letters or words, also over a line end (126.9 "ⲁϯϣⲓ ⲁⲣⲁⲩ" for ϣⲓ ⲁϯ ⲁ|ⲣⲁⲩ; 128.8 "ϩⲱⲟⲩ ⲁⲛ" for ϩⲱⲁⲛⲟⲩ) → text as printed, `app.correction` (123.25); a "vgl. p, l" in the same footnote → a second row `parallel` (119.13).
  - A bar printed over a ⲃ apart from its top, even where the two touch at grey < 130 by one narrow row (127.1, 6, 19, 21) → a stroke on ⲃ (§3.50; extends 100.26).
  - A raised thick bar at the line end that starts over the last letter and runs on beyond it (126.10 ⲛⲕⲉⲡⲣⲟⲥⲱⲡⲟ̄, 60 % of ⲟ) → a stroke on that letter by the ≥ 50 % rule (103.3); the run beyond the letter goes in the note.
  - A square, three-armed Ε printed in a Coptic line where the round ⲉ of the font is expected (127.14, a stem and three arms on the pixel rows) → the letter ⲉ, with a `print` note; residual risk another letter or sign.
  - A small round point on the baseline 2 px before a word, after an ordinary word space (129.29 ⲛ̄ϩⲏⲧϥ̄ ∙ⲟⲩⲛⲧⲉ, darkest grey < 90) → the point sign `∙` (34.12) written before the word without a space; not a dot of illegibility (a lone illegible dot stands at the dot pitch, 45.33).
  - A restored ⲡ under a nomen-sacrum bar that also covers ⲛⲁ after the bracket (129.14 [….ⲡⲡ̄]ⲛ̄ⲁ̄) → the bar on the restored second ⲡ and on ⲛⲁ, the first ⲡ bare (113.30, 50.23).
  - The kephalaion numeral with one bar over a restoration bracket and the extant letter (127.24 [ⲛ]ⲃ̄) → `[ⲛ+]ⲃ+` (113.30).
- Decided 2026-12-07 (pages 131–135):
  - "x zu streichen" (135.19, ϫⲉ at a line end) → `app.correction` with x as lemma and no reading; the text stays as printed (73.29; vocabulary variant
    `a896365`).
  - An enlarged initial and the small letter after it under one bar in a restoration at a line start (135.27 [Ⲙ̄ⲙ̄]ⲉ, bar 495–546 over both) → `[^ⲙ+ⲙ+]`, each letter
    by the ≥ 50 % rule (113.30); an enlarged initial with a bar of its own in ekthesis (134.12 Ⲙ̄ⲡⲥⲙⲁⲧ) → `^ⲙ-`.
  - A short oblique stroke above the curled top of ⲝ, apart from the letter (133.10 ⲧⲥⲁⲣⲝ̀, 6×) → oblique stroke `ⲝ'`, like ⲥ, ϩ, ⲗ, ⲡ, ϥ, ⲁ, ⲕ, ϫ, ϣ.
  - A letter printed in half-tone (134.8: an Ε at darkest grey 85 against 63 for its neighbour) whose pixel rows show the strokes of a font letter → that letter
    (127.14), the greyness in the `print` note as a residual risk.
  - A round point in the interline below a line's sublinear-dot row (133.20: 664–669, rows 1065–1072, 16 rows under the centre of l. 19 where that line's dots stand
    8–14 rows under it, area 12, darkest grey 105), with no place in either line's dot rhythm or word spacing, is not encoded; position and greyness in the note as
    a residual risk (extends §3.43 to a darker spot).
  - The title of a kephalaion with "leer" inside it (133.6 ⲥⲉ leer ⲛ̄ⲁⲇⲁⲙ) → `vac.` in the title line; the marginal numerals standing between the two title
    lines under their own bars go on the upper line (30.14), the bars are their strokes (§3.51).
  - A thick bar 12–14 rows above a line-start restoration and the extant letter after it, with only dots under it on the line above (133.27 [ⲛ̄]ϥ̄) → a stroke on
    both (§3.45, 113.30).
- Decided 2026-12-08 (pages 136–140):
  - A footnote that prints the added letter as a grey block ("30 ▪ in ⲉⲛⲑⲩⲙⲏⲥⲓⲥ über der Zeile", 138.30): the place inside the word is not legible, so the
    text stays as printed; `app.added-above` with the printed word as lemma and ▪ as reading, the probable letter in the note (75.9).
  - "Zu x vgl. Till, Achmim. Gram. § n" (140.21) refers a construction to a grammar, not to another passage: `app.grammar` (not `parallel`), lemma the printed
    words, no reading; vocabulary variant `71c7001`.
  - A footnote numbered by the previous line for a word that stands on the next one (140.8 "7 In ϣⲁⲥϭⲁⲣϭⲥ̀ …") → the row on the line of the word with `printed=N`
    (§3.11, 129.19).
  - A curved (arched) stroke over a final ⲥ (140.8 ϣⲁⲥϭⲁⲣϭⲥ̀, 750–767) is the oblique stroke of ⲥ (`ⲥ'`), like the arched stroke over ϥ (66.8).
  - A small spot at mid-height right after a letter, not in a word space (136.18: 2 × 2 px, darkest grey 171, 4 px after ⲥ of ⲙ̄ⲙⲁⲥ), is not a middle dot: §3.48
    covers points standing alone in a word space; a spot paler than 165 that is not in a word space is not encoded, position and greyness in the note (§3.43).
  - A lone ϯ at a line start set off by an ordinary space (139.14 ϯ ⲛ̄ⲥⲣ̣ⲧϩⲉ, 15 px wide) is the letter ϯ, as between two words (101.21).
  - An enlarged initial that the editors restore at a line end after an ordinary word space (138.26 [Ⲥⲁⲡ]) → `[^ⲥⲁⲡ]`, no `%` (93.10, 75.13); an enlarged
    letter with its own bar after "leer" in mid-line (136.20 Ⲙ̄ⲡⲗⲁⲥⲙⲁ) → `^ⲙ-` (134.12).
  - Two separate bars over the two ⲛ of ⲙⲛⲛ with ⲙ bare (139.19), or over ⲛⲛ alone (139.1) → each ⲛ its own stroke, `ⲙⲛ-ⲛ-` / `ⲛ-ⲛ-` (54.20).
- Decided 2026-12-09 (pilot pages 141–145, worktree b01, uncommitted):
  - A ϯ wider than the page's other ϯ (142.26: 22–23 px against 16 px on l. 23) that stands 3 px from the next letter inside a word, with one stem and one straight
    cross-bar on the pixel rows, is the letter ϯ (ϯⲛⲟⲩ), not the cross sign; the cross stands free (39.19). Width alone does not make the cross.
  - A turnover word printed right-aligned beneath the last line without a margin numeral (143.32 ⲟⲩⲁⲓ̈ⲛⲉ, band 1616) stays in the line it continues, as a separate
    token, with a `print` note; a turnover with its own margin numeral is its own text line (85.35, 55.34).
  - A soft-edged glyph the width of ⲟ with dark sides and a clear counter on the pixel rows (143.30: sides grey 41/26, counter 224) is a smudged ⲟ (95.23), not a
    block; a filled box with no diagonal or right leg at grey < 95 (143.29) stays a block `▪` even where the sense calls for a letter (§3.39), the sense in the note.
  - A round point standing wholly above the x-height between two words is a high point `˙` whatever its size (144.28: about 7 × 7 px, area 79, grey 88, against
    area 6 at 112.33), as size does not decide a middle dot (77.31); residual risk that it is a blemish, noted.
  - "Polotsky x" (145.10 "Polotsky ⲟⲩⲛⲧⲉⲩ ⟨ϯⲟⲩ⟩ ⲛⲣⲉⲛ „Sie haben <fünf> Namen“") reports a supplement proposed by one named scholar → `app.conjecture`, text
    as printed, the supplemented form with its ⟨⟩ as the reading, the name and the German gloss in the note (122.11). Vocabulary variant "Polotsky …" added to
    `conjecture` (id unchanged, two lines changed); all 138 TEI pages validate "ok" afterwards (`temp/kephalaia_reading/evidence/validate_all_after_vocab.txt`).
  - Applied, not new: join bars below 50 % on one letter → the other letter only (145.6 40/60, 145.9 46/53; 96.27); both ≥ 50 % → one group bar (145.25 52/60,
    145.32 50/60; 65.29, 144.11); a tick standing clear above a letter → oblique stroke (143.25 ϩ, 144.6 ⲣ, 144.7 ⲟ, 145.5 ϩ, 145.30 ⲕ; 82.12); pale points inside a
    word, not in a word space, are not encoded (145.6, 145.21; 136.18); a pale point alone in a word space at mid-height is a middle dot (144.8, grey 161; §3.48).
- Decided 2026-12-10 (pages 146–150, worktree b01, uncommitted):
  - "Lies x (Polotsky)" (146.23 "Lies ⲁⲣⲁ⟨ⲓ̈⟩ ⲁⲛ (Polotsky)") is a correction the editors adopt and credit to a scholar → `app.correction` with the footnote's ⟨⟩
    in the text (51.26), the name in the note; it differs from "Polotsky x" without "Lies" (145.10, `conjecture`).
  - "Am Ende der Zeile nachgetragen x" / "Am Anfang der Zeile nachgetragen x" (148.3 ⲣⲓⲙⲉ ⲙ̣ⲛ̣, 148.4 ⲁϣϭⲏⲗ ⲉⲩ): words added afterwards at a manuscript line edge,
    not set apart in the print → new id `app.added-at-line-edge`, no lemma, the added words with the footnote's dots as the reading, text as printed (as
    margin-addition 113.32); vocabulary id added, uncommitted; all 143 TEI pages validate "ok" afterwards.
  - An unnumbered "Lies x" after a numbered footnote, separated by a dash (148.4 "— Lies ⲛ̄ϣⲥⲛ̄ⲥⲏϥⲉ"), belongs to the line of that number → a second row on it.
  - A word printed with a letter other than the expected one and without a footnote → kept as printed, the expected form in the note: ⲭ for ⲕ (147.31 ⲉⲧⲙⲁⲭϩ̣̀,
    149.3 ⲡⲉϥⲣⲱⲭϩ̀), ⲅ for ⲡ (148.17 ⲁⲧⲅⲉ), ⲱⲩ for ⲱⲟⲩ (150.15 ⲥⲉⲛⲁⲕⲁⲣⲱⲩ).
  - ϫ against ⲭ: a closed base stroke under the crossing makes ϫ (149.21 ⲁϥⲡⲁⲣϫϥ̄, 150.4 ⲛ̄ⲥⲉⲡ̣ⲁⲣϫⲟⲩ). ϥ against ⲩ: a descender below the baseline at 8× makes
    ϥ (147.22 title ⲧϥⲧⲟⲉ). ⲯ against ϯ: arms rising from the stem in a cup make ⲯ, a straight cross-bar ϯ, compared on the same page (148.13/15, 149.11/31/33,
    150.3/5/13/20/23/29/31 ⲯ; 150.8/10 ϯ).
  - A dot right of the descender of ϥ (147.32, 148.33, 149.16 ⲁϥ̣ϯ) belongs to ϥ, as a dot right of the ⲣ descender to ⲣ (rule 18).
  - Lacuna dots and a restoration inside one editors' bracket (150.32 [. . . . . ϩⲙ̄ ⲡⲁⲓ]) → one bracket with the dots and the restored words, `[..... ϩⲙ- ⲡⲁⲓ]`;
    the dots compile as lost gaps inside the restoration.
  - A letter carrying both a stroke and a dot (149.29 ⲡ̣̄) → `ⲡ_-`.
  - The ⲣⲓⲙⲉ "weep" of kephalaion 59 is printed with a plain ⲓ every time (148.3–29, 150) and is written so.
  - Applied, not new: a whole word above the line → `\…/` round it, with its stroke (146.1 ⲛ̄ⲛϭⲁⲙ, 148.25 ⲣⲓⲙⲉ; 52.16); a "Lies" that transposes or removes printed
    letters → text as printed (147.10, 147.11, 148.4; 73.29, 123.25); margin numerals between two title lines → the upper line (148.22; 133.5); a restored enlarged
    Ⲡ with letters inside the ekthesis bracket (147.23/31, 149.4/14/29; 75.13); letters standing alone between lacuna dots (149.11/32, 150.12/13; 104.12); a
    raised line-end bar (149.8 ⲡⲛⲟⲩ̄, 72 %; 103.3); bars over ⲃ apart from its top (148.24, 149.20/24, 150.5/14/28; §3.50); oblique strokes (147.26/28/29/31,
    148.10/11/20/29, 149.3/15, 150.9/25); one bar over two letters both ≥ 50 % and centred on the junction (148.11/20, 149.3/20/24/28/31, 150.7; rule 17); a
    bar at 46/60 % → the second letter only (150.6 ⲛⲛ̄, 150.29 ϩⲛ̄; rule 10); "leer" in mid-line with the next section in the same line without an enlarged
    letter (146.1, 146.8, 150.23; 141.14); specks inside words or below the dot rhythm are not encoded (146.19/21/24/26, 147.25, 150.27, 150.29; 136.18).
- Decided 2026-12-10 (pages 151–176, worktrees b03–b07, uncommitted):
  - A line written above the page and marked for insertion after a named line (152.3) is a `margin-addition` at that line, with no lemma and the footnote's words as
    the reading. Letters printed beyond the column edge at the line end (153.32) remain in the text as printed and are recorded as a side-margin addition with the
    printed letters as lemma. Smaller-script lines added later (153.33–35) use `written-small`, one row per line with no lemma or reading; the text remains as printed.
  - Points inside an ornamented title are encoded only where printed: 155.7 has two, while the title's diples at 155.31 have none. A side-margin addition before the
    first word (156.26) is `margin-addition`, no lemma, the added letters as reading.
  - Cross-hatched words are represented by `▨` (`hatching`) and kept in the transcription (157.7–8, 158.5/6/8); `page-condition` records the papyrus damage once at
    the first named line, with the other affected lines in its note. A "Lies" that names haplography as the cause (157.28) still adds the missing letter with ⟨⟩;
    "x am Ende durch übergesetzten Punkt getilgt" (157.17) encodes `⟦x⟧`, with no printed point.
  - A line below the page that says where it follows (158, after l. 20) is a `margin-line` at `loc="bottom"`, no lemma, words as printed in the note as reading, with
    the continuation point in the note. "… nachgetragen" of the final words (158.20) gets new id `app.added-later`, with the printed words as lemma, no reading.
    "N ist nachgetragen" (165.24) gets new id `app.line-added`, no lemma or reading; a line range "N—M kleiner geschrieben"
    (164.6–8) gets one `written-small` row per line. A bottom line that gives an insertion proposal (163.31) is a separate `conjecture` row at the named line; the
    line below the text itself remains a `margin-line`. "x klein nachgetragen" (166.6) uses `written-small`, printed letters as lemma, and the later addition in the
    note. "x entspricht y gleich z" (166.29) is `parallel`: lemma x, reading z, y in the note, text unchanged.
  - A source reference completing a restoration on the next line (167.16–17) uses `restoration-source`, keeping the printed brackets and recording the full form as
    the reading. `In y das erste x über der Zeile` (167.3) is a word-level `added-above`; text not printed in the line but located above a named line (167.15) or
    between two lines (168.10) is an apparatus row with no lemma and the quoted words as reading. When "x über der Zeile" does not identify which repeated x is raised
    (168.2), keep the printed text and state the ambiguity in the note. A `margin-addition` before the line (168.11) keeps the printed text, with the line word as
    lemma and the margin form as reading. "x unklar" for a clearly printed word (168.30) is `sic`, not an uncertain-letter reading.
  - On p. 165, numbered line 26 is retained as an empty line, not `vac.`: the title belongs to l. 25 and the edition does not print "leer" at l. 26. The special
    p. 70.8–9 rule for a centred numeral with no text on either numbered line does not apply.
  - "x über der Linie" (172.5) is the same whole-word `added-above` case as "x über der Zeile". Traces written above the line end inside reversed brackets, with no
    insertion point specified (172.31), are an apparatus row with the line end as lemma, the traces as reading, and the bracket direction in the note. "Am Ende lies"
    (174.12) is a `correction` variant; four `Papyrusloch` entries (176.26/28/29/30) use new id `app.papyrus-hole`.
  - Continuity checks resolved: p. 161 l. 31 is not a new kephalaion; 65 continues through p. 163, and 66 opens at 164.9. Kephalaion 69 ends at 169.22; 70 opens
    at 169.23 and continues through p. 174, with 71 opening on p. 175 and 72 on p. 176.
- Decided 2026-12-10 (p. 171, worktree b06, uncommitted):
  - A footnote that gives only a word form, with no German word (171.12 "12 ⲙ̄ⲡⲫⲉⲅⲅⲟⲕⲁⲧⲟⲭⲟⲥ." against the printed ⲙ̄ⲫⲉⲅⲅⲟⲕⲁⲧⲟⲭⲟⲥ), is read as an implied
    "Lies": a letter it adds → `⟨x⟩` in the text and `app.correction` (51.26, 57.22); a letter it replaces → text as printed (89.5). The bare wording goes in the
    note; no vocabulary variant (there is no German phrase). Residual risk: a bare form could also report the manuscript; coordinator to confirm.
  - Applied, not new: "(?)" after one word inside a longer printed restoration (171.29 [ⲙⲣ̄ⲣⲉ (?) ⲛⲧⲉ ϯϯ]ⲉ) → `[ⲙⲣ-ⲣⲉ(?)] [ⲛⲧⲉ ϯϯ]ⲉ` (27.12, 79.1); a dot joined to the
    foot of ⲓ by a 1–2 px neck (171.28) → `ⲓ_`, reconcile flag explained (cf. 104.10, a dot joined to the tail of ϩ); a curved stroke from the top of ϭ arching over ⲥ (171.10, 171.26) → `ⲥ'` (140.8).
- Decided 2026-12-10 (pages 177–181, `reading/2026-12-10`):
  - "In x zwischen y und z Lücke" (177.16) is the same physical gap as "Loch im Papyrus" (176.26): `app.papyrus-hole`, lemma the word, no reading, text as
    printed (vocabulary variant, `880e7ce`).
  - "x am Ende Dittographie" for letters at a line end that repeat the start of the next line (177.6 ⲉⲧ̣ | ⲉⲧⲧⲣ̄ⲟⲩⲁⲓ̈ⲛⲉ) → `{x}` at the line end where the footnote
    puts it; "N/M x x Dittographie" over a line end (178.4/5 ⲛⲉ[ⲩ] | [ⲛ]ⲉⲩ) → the second occurrence is the surplus (118.9), app row on the second line.
  - "x scheint Dittographie" (180.31) → `dittography` as usual, the hedge in the note; the surplus goes on the occurrence the lemma quotes (116.27). A printed
    restoration that runs over the end of the surplus is split at it (`ϩ[ⲛ]} [ⲉⲥ]`, 51.31). "Lies x. Desgl. N" (180.16, 22) → the same `correction` on both
    lines (vocabulary variants, `f3d6e1c`).
  - "ⲓ̈ in ⲡⲉⲓ̈ über der Zeile" where the line prints ⲓ without the diaeresis (180.15) → `\ⲓ/` as printed, the footnote's ⲓ̈ as the app reading (43.24).
  - A short oblique stroke on the baseline rising to the right, after a closing bracket and before a word (180.31 [ⲟⲩⲁⲃⲉ]‚ ϣⲟⲟⲡ; darkest grey 93, 11 × 7 px) is
    neither an apostrophe (raised) nor a point (round) → new sign type `comma` (`‚`) in `model.SIGNS`, `decompile.SIGNS` and the skill table (`27713e1`); a
    similar mark paler than grey 150 (180.31 after ⲙⲙⲁ, grey 158) is not encoded (§3.43).
  - A raised comma-shaped mark at the very start of a line, before the first word (179.1 ʼⲁⲥⲣ̄ⲫⲑⲟⲛⲉ, darkest grey 99) → apostrophe sign where it stands (27.1);
    residual risk that it is a speck of the plate.
  - The centred numeral of a new kephalaion printed on the same line as the last words of the previous one (181.31 [ϣⲙⲟⲩⲛ ⲙⲙⲁ] … ⲟ̄ⲉ̄) → the line keeps its text
    in the old kephalaion; the numeral is encoded as a kephalaion-number note on that line (`margin N … right`), and the new milestone goes on the title line.
  - A title wholly restored with a printed "(?)" after it inside the bracket (181.32 [ⲉⲧⲃⲉ ⲧⲉⲡⲓⲥⲧⲟⲗⲏ (?)]) → one restoration with cert=low (79.1); margin
    numerals printed in restoration brackets with their bars inside → `[ⲟ+ⲉ+]` (104.22, 113.30).
  - A bare `[` at a line end after a restoration that is already closed by dots (180.14 "[ⲙ . . . . . . . . [") → the restoration closed after the dots and the bare
    bracket as `⁅=open-bracket⁆` inside it (84.17); a "Lies" whose added letter has no stroke while the printed neighbour has one is copied as printed (181.29 ⟨ϩ⟩ⲥ̀).
  - Applied, not new: dotted ϣ only with a round dot in the lower bowl apart from the tail (181.14, 181.20; §3.28); ⲯ against ϯ at 8× (178.5, 178.11, 180.9);
    ⲝ̀ with a separate short stroke (177.18, 179.4/5; 133.10), 178.9 ⲝ without one; join bars at 50–61 % on both letters → both (180.20–24, 181.18); a stroke
    over ⲛ only when ⲙ is below 50 % (177.20, 178.10 at 47 %); bars printed inside restoration brackets (177.29, 178.20, 179.3/8/14, 180.14, 181.22); a dot
    joined to the stem by a pale neck (178.1 ϯ̣; 171.28).
- Decided 2026-12-10 (audit of 010–017, 049, 159, 183, `claude/upbeat-dirac-rnqkpq`):
  - A small dot under an enlarged initial at sublinear-dot height (159.28 under Ⲡ, 6 px at grey < 150, darkest 111; 17.16 under Ⲟ, 6 px) → encoded as a
    sublinear dot, with a note giving size and grey; a point of 2–3 px at grey < 150 (183.21 under ⲁ of ⲥⲁⲡⲱⲣⲏⲥ, 2 px, darkest 111) is a speck and is
    not encoded. Boundary: ≥ 5 px at grey < 150 and darkest < 120 → dot.
  - A raised dark mark inside a dot run (17.13, darkest grey 93) → apostrophe written inside the run (`..ʼ........`), as 76.9; the earlier "speck" note
    was replaced.
  - Applied, not new: the ≥ 50 % rule on the densest bar row, with exactly 50 % → both (159.14 ⲛⲛ 50/57 %, 65.29); a bar centred on the join covering
    both letters ≥ 50 % → both (183.4, 183.32 ⲛϥ 53/53 %; 17.17 ⲙⲛ 33/41 %, §3.17); ϩⲛ/ϩⲙ bars with ϩ under 50 % → ⲛ/ⲙ only (10.11, 11.16/23/28, 13.2/9,
    14.28, 15.24/32/34, 16.14/15/21); ⲯ against ϯ at 8× (159.2, 159.5: ⲯ).
- Decided 2026-12-15 (182, 184–185):
  - 182.8 x635/y600 is under the left arm of ⲧ, level with the foot, inside a word. It is neither a sublinear dot nor a point
    in a word space. Do not move a baseline fragment down to make a dotted letter.
  - 184.3, 6, 17: measure each occurrence separately even in the same abbreviation. At x722–791 the bar covers ⲩ (10/17),
    ⲙ, ⲛ and ⲭ (19/22), not ⲥ. At x835–893 and x992–1044 it covers ⲛⲭⲥ, not ⲙ. In 184.10 close the restoration opened
    at x987 at line end: 184.11 opens its own bracket.
  - 184.22 x498/y1221 → dotted ⲣ. Darkest grey exactly 120, ten pixels below 150, five below 130. The separate round point
    matches the placement at the foot of ⲣ in 184.14 (§3.48). This boundary case needs the same-page control; it does not
    lower the threshold for isolated specks. The two following dots x512,566 belong to ⲁ and ⲛ respectively.
  - 185.28–31: a bare `[` followed by dots and a fresh `[` on the next line with no intervening closer → `open-bracket`
    on 28; the first nine dots of 29 are illegible. A bare `[` with a matching `]` after twelve dots on 30 → one lost
    run on 30, notes on both lines, no additional uncounted loss on 29. The `]` on 31 has no opener → `‡` after thirteen
    illegible dots.
  - 185.31 "Rest nicht zu lesen" → `illegible`, not `not-read`. 185.32 "teils zerstört, teils unlesbar" →
    `destroyed-illegible:line` (lost because destruction is named); one line, no invented division between the two conditions.
  - 186.19: count the visible diagonal remnant x951/y1066 as the third of ten illegible dots. Four pixels below grey
    150, darkest 101, at the height and pitch of the dots x923 and x975. Spacing alone would not suffice. The iota
    x1183 has a thick foot but no pale neck (darkest 68 on y1067) and ends at y+10 like the plain iota in 186.22;
    unlike 171.28, no distinct dot below the normal end of the stem. Compare the detached dot at y+14 in 186.6.
  - 187.1: keep the printed barred nu and first rho, supplying a second nu after the first. The apparatus reading has
    neither bar (113.37). Do not extend the correction to 12 or 23. Affirmative "x zu lesen" (187.26) is a correction
    like "Lies x": supply only the missing ⟨ⲗⲟ⟩. Distinguish the negative statement of 185.31.
  - 187.21: the five dots x802–871 in the above-line footnote correspond to exactly five restored letters directly
    after the four named letters. Enclose the whole word, including its bracketed ending, in `\…/`. Keep the five
    dots in the apparatus lemma only. The scope over the restoration is inferred from this match.
  - 188.9: one baseline dot x595 before a grey block x621 at the normal 26 px pitch → `. ▪`, one illegible
    letter and a separate sign, not two dots or punctuation. On 188.15 close the loss after six dots x565–698
    before the extant text, with a `bracket` note (35.31). On 188.27 keep both printed final sigmas; the
    editors' shorter reading belongs only in the apparatus.
  - 189.16: "Zweites x in y über der Zeile" identifies the second tau (129.27). Mark that tau above the line;
    keep the oblique over ϩ and diaeresis on ⲓ in the text, neither in the lemma. The next note quotes
    ⲕ̣[ⲱ]ⲧ̣ at the end of 16 and ⲧⲉ at the start of 17, calling tau a dittography. The printed line ends
    at the closing bracket after omega. Keep both occurrences in the `app.dittography` lemma on 17 only:
    do not supply the dotted tau on 16 or mark the sole printed tau of the pair as surplus on 17 (contrast 178.4–5).
  - 189.19: a round mark x1082/y1050 over the right tip of tau inside a word has neither a stroke's length or
    slope nor the interword position of a high point (144.28). Record in a print note, not as a sign.
  - 190.8: close the restoration opened at x1079 at line end (as 184.10); 9 has its own opener. On 10 the
    isolated baseline point after the word space ends the chapter (as 34.12). In contrast, the single dots
    opening 25 and 30 stand at gap pitch before epsilon and a block respectively: one illegible letter each.
  - 190.18: empty brackets x963–1044 and the following printed `leer` are separate: uncounted loss then blank.
    On 25–26 the shared bar distinguishes the occurrence quoted in the dittography note: mark the opening
    phrase of 26 as surplus, not its unbarred counterpart on 25. On 22 keep both ⲟⲩ in the text: the shorter
    reading is explicitly a correction, not a statement of dittography.
  - 191.23: "Der Text ist nicht in Ordnung" → `app.text-defective` at the cited line, with neither lemma
    nor reading. The editors identify no word and offer no correction. Do not attach `sic` to the whole
    line or to the letters beside the gap. Retain the four illegible dots and the two dotted letters.
  - 193, above the header: the framed numeral at upper left, identified by the editors as the start of
    quire 9, is a manuscript signature (`quire 211 | ⲑ_` → framed `fw type="signature"` with its own
    zone and `num value="9"`). It is not a second page number or a chapter. The frame is not a stroke.
    Keep the detached point x505/y221 (seven pixels below grey 150, darkest 119). The editors quote
    undotted theta: `app.quire-start` at `quire`, quotation as lemma, no replacement.
  - 193.24: `dotsheet.py` covers text lines, not titles. Check dotted title letters independently at
    high magnification (§3.56): here eight points x927,945,964,981,996,1012,1026,1039, one per letter.
  - 195, below 31: the closing bracket, five letters and abrasion belong together in the reading of
    `app bottom margin-line`, without a lemma: `‡ⲧⲉϩⲁⲕ ⁅=abraded⁆`. Keep the loss of unknown extent
    in the quotation, not as a gap on 31 or an extra line. Declare the editorial category even if used
    only in the apparatus, and show its vocabulary description with the affected reading.
  - 196.22: the small descending tick to the upper right of ⲁ (x855–857, y1180–1181) stands clear
    of the letter at 13×. Keep it as oblique, like the tick on 82.12, though much fainter here.
  - 196.24: two adjacent straight crossbars (36 px together) and two stems of ordinary ϯ height,
    as on 6 and 29, give ϯϯ. Contact at the tips does not turn them into a sign (cf. 39.19).
  - 196.31–34: only 31 has `leer`. Keep both empty numbered rows (165.26) before the barred
    ⲡⲁ. As on 88.34, a repeated chapter number is a `number` row without a new milestone.
  - 197.1–3: the restored barred 82 opens the chapter on 1. The repeats at y402/401 belong to
    the first title line, 2. On 3 the points at x863,881,1028 belong to ⲛ, ⲧ and ⲛ.
  - 197.15 (§3.61): `ⲛ+ϥ+;ⲑ+ⲃ+` gives two adjacent supralines within one word. The semicolon
    is a draft boundary only, not a sign or word division. The plain combining marks alone would
    not distinguish this from a four-letter bar.
  - 197.18: `original-reading` (94.10), with the corrected letter ⲉ as lemma, earlier ⲁ as reading
    and the named word in the note. Leave ⲙⲙⲉⲩ as printed. The wide ϯ immediately before ⲃ is a
    letter as on 22 and 26, not a free-standing cross. On 30 the same position has ordinary ⲧ.
  - 197.27: `[ⲧ .]` in one pair. On 33 the query applies to the whole restoration `[ⲁϩⲧⲉ(?)]`.
    On 34 the intensified abrasion formula is still `abraded-heavily`, loss of unknown extent
    after the surviving letters, not a whole lost line.
  - 198.5: the footnote excludes ⲉⲛⲁϣⲱⲥ without quoting a lemma. Keep the broken text as printed;
    the excluded form is the reading of `rejected`, not a restoration.
  - 198.14–18: the opening bracket on 14 has no closer on 15 (80.22). The one after ⲛ on 17
    closes after ⲙ on 18. Record the break on both lines and group the five dots, words, blank,
    three dots and ⲙ in one restoration on 18. Inside it `leer` is `blank-probable` (102.36),
    not `vac.` as on 1 and 26. The enlarged ⲉ after the latter is mid-line, not ekthesis.
  - 198 bottom: one `bottom-lines-added` report, no lemma or reading. The editors mention three
    added lines in smaller writing but quote none. Only separately quoted lines warrant separate
    `margin-line` readings (165). Do not infer their contents, extent or point of insertion.
  - 199.12: the 78 px step (x878 to x956) after the abrasion label meets the unmarked space
    rule (67.18). Record `abraded` and `%` separately. The spacing is a fact of the print,
    not an estimate of lost letters or an editorial vacancy. Only 4, 23 and 31 have `leer`.
  - 199.16: the only footnote has no line number. Assign by content as at 57.11, but without
    `printed=N` since there is no preceding number. Only the free word ⲡⲕⲉⲟⲩ matches the
    correction by addition of a single ⲉ; 21 ends the longer word ⲉϥⲣ̄ⲡⲕⲉⲟ before a separate ⲛ.
    Write ⲡⲕⲉⲟⲩ⟨ⲉ⟩, `correction` with no quoted lemma, and explain the attribution.
  - 199.33: a bare `[` at the page break before a fresh pair on 200.1 stays `open-bracket`
    on 199.33. Do not borrow the two dots or the closer from the next page.
  - 200.9–13: both repeats of barred 83 are level with the middle row of the three-line
    title. Attach them to 11 (34.15), not to the first row. The only new milestone is on 9.
    The restored enlarged ⲡ on 13 projects into the margin; mark ekthesis.
  - 200.21: `ⲇ(?) ⲛⲕⲩⲣⲧ(?)` has two independent queries, neither on restored material
    nor explained by a footnote. As at 95.32 leave the letters intact. Use one `app.uncertain`
    per query, each lemma the immediately preceding word, no replacement, and say where the
    inline `(?)` stands. Do not extend the doubt to the preceding restoration (contrast 89.12),
    supply sublinear points or encode the queries as manuscript signs.
  - 201, footnote after 24: an arrow points to two later lines in smaller script above the
    manuscript page. No insertion point is given. Use `app top top-margin-line` for each
    quotation in order, without lemma. Both begin with `‡`; keep the three and one bare
    dots and four bracketed dots of the first quotation out of the numbered text. Contrast
    152.3 (an explicit insertion point) and 165 (quotations below the page).
  - 201.24: the correction adds only ⟨ⲙ⟩ before ⲛ̄; retain the printed word division (125.21).
    In the footnote the bar x652–671 covers 10/21 of ⲙ and 8/15 of ⲛ; mark ⲛ alone.
  - 202.5–6: keep printed ϫⲏϥ and ⲛ̄ⲧⲁⲣⲟⲩⲱ. The first note replaces ϥ with ⲕ
    (`correction`, both forms quoted, as 106.2); the second queries ⲛ̄ⲧⲁⲣⲟⲩⲟⲩⲱϩ
    (`conjecture`, no lemma, as 39.24). No inline supply even though the proposal only
    adds letters. On 33 the judgement follows the word **inline**: as at 168.30,
    `«ⲙ-ⲙⲟⲩⲓ*ⲉⲩⲉ»` and `app.sic`, no reading. It does not qualify similar words on 23–28.
  - 203.5, 11, 15, 28: on 5 only ⲃ is above the line. As on 118.30 give the whole
    word `ⲛ-ϩ\ⲃ/ⲏⲧⲉ` as lemma and ⲃ as reading. On 11 and 15 the same proposed
    ϩⲃⲏⲧⲉ replaces two different forms (ⲧⲃⲏⲧⲉ and ⲧϩⲏⲧⲉ); neither is an omission.
    A comparison after a correction takes the printed form as lemma (11, referring
    to 4 and 19; as 119.13). A bare comparison with no unique target takes neither
    lemma nor reading: 28 refers to 5 but has **both** ⲁⲧϩⲃⲏⲧⲉ and ⲧϩⲃⲏⲧⲉ. Record
    `parallel` on 28; do not transfer the raised ⲃ to either occurrence.
- Decided 2026-12-24 (pages 205–209, `reading/2026-12-24`):
  - "In x vor dem ersten y ein z ausradiert" (206.1, the footnote printing a grey block for y) → `app.erasure` with the printed word as lemma and the erased letter
    as reading; text as printed (vocabulary variant `3db5bf2`, id unchanged; 51.10).
  - A thin oblique hairline under a letter (208.18 under ⲁ of ⲟⲩⲙⲁⲓ̈ⲧ: 2 px wide, rows 1037–1042, darkest grey 89) is not a sublinear dot, which is round:
    not encoded, position and greyness in a `print` note as a residual risk. A sublinear dot is encoded only when round (§3.28 for ϣ, here for every letter).
  - A printed bracket holding only lost dots that stands left of the text column at a line start (209.25 "[.]", x490–514) marks ekthesis like a restored enlarged
    initial in the bracket (75.13): the lost first letter is taken as the section's initial; the line gets `ekthesis`.
  - A first letter of a title line printed in half-tone (208.13 ϫ of ϫⲉ, a grey fill with the crossing and base at grey < 110) → that letter (134.8), the
    half-tone in the note.
  - Applied, not new: "ⲓ̈ über der Zeile" where the line has two ⲓ and the footnote does not say which (205.13) → text as printed, `added-above` with lemma ⲓ (168.2);
    "Das zweite ⲧ in …" (207.13; 129.27), "x in y über der Zeile" (209.1, 209.15; 48.20); a short tick clear above a letter, darkest ≤ 94 (205.2 ⲩ, 207.6 ⲡ,
    209.28 ⲡ) → oblique stroke (82.12); pale points darker than 120 not reached (205.25 166, 207.5 150, 209.20/21 147, 209.28 136) → not encoded (§3.43);
    ⲧⲉⲩⲟ printed with ⲉⲩⲟ (205.17, 206.23) kept as printed (147.31); a dot joined to the tail of ϩ (209.31; 104.10); margin numerals between two title rows →
    upper row (208.12; 30.14); dot runs at 19 px pitch counted as printed (208.13; 63.8); a block at a line start, dark left and pale right (208.25; 118.23).
- Decided 2026-12-24 (pages 210–214, `reading/2026-12-24`, second run):
  - A running title whose diples are printed only as faint traces in their usual places (211 header: point x824–826, broken strokes x1023–1037, darkest grey
    107–163) → the full ornament `> · … · <` as on every page, the greys and positions in a `layout` note; the ornament is read, not restored.
  - A short horizontal stroke at mid-height (x-height centre), standing free before a word or an opening bracket (213.27: x538–546, rows 1399–1400, about
    9 × 2 px, darkest grey 71, 3 px before [ⲡ]ⲁϫⲁⲓⲥ) → new sign type `dash` (`‐`, U+2010) in `model.SIGNS`, `decompile.SIGNS`, the skill table and §7 (`3fa2d37`).
    It is not the hyphen-minus `-` of the draft, which marks a stroke on the letter before it.
  - A footnote whose line number is printed as a grey block ("▪ ⲕⲁϩⲕϩ zu lesen!", 212) is assigned by content to the one line whose word it fits (212.3
    ⲛⲥⲕⲁϩⲕ̀), without `printed=N` (199.16). "x zu lesen!" with an exclamation mark is a correction like "x zu lesen" (187.26): only the missing letter is
    supplied, `⟨ϩ⟩`, the printed oblique stays.
  - A short tick standing clear above a letter with the shape of a stroke, darkest grey between 94 and 120 (214.5 ϫ̀: x985–989, rows 466–467, area 7, grey 103) →
    oblique stroke (82.12, 196.22); a round point that pale is not encoded (§3.43). The greyness goes in the note as a residual risk.
  - A thick bar 11–16 rows above the first letters of a line, below the baseline of the line above (210.31 ⲥ̄ⲏ̄[ⲣ̄], 211.13 ⲏ̄, 212.7 ⲧ̄ⲗ̄[ϭⲟ]) → a stroke on the
    lower line by the ≥ 50 % rule, the other reading in the note (§3.45, 105.6).
  - Applied, not new: "Lies x" removing a printed letter (210.17 ⲉⲧϥϩⲱⲙ → ⲉⲧϩⲱⲙ) → text as printed (73.29); "Lies x" adding a letter (212.19 ⟨ⲙ⟩, 214.4 ⟨ⲡ⟩ⲫⲑⲟⲛⲟⲥ;
    51.26, 180.16); "abgerieben" then a 78 px blank (212.29; 199.12); a pale point alone in a word space at mid-height → middot (211.2, grey 156; 125.9); an
    apostrophe after a word-final vowel (211.19 ⲣⲉʼ; 115.11); the end mark :— after a word space at a kephalaion end (213.20; 183.9); margin numerals between two
    title rows → upper row (213.23; 30.14); "leer" followed by an ordinary letter (212.22, 212.31, 214.27; 141.14) or by an enlarged one (211.3, 213.12,
    214.19, 214.32); a dot under an enlarged letter (214.32 Ⲉ̣; 55.19); a dot joined to the foot of ⲓ (213.29, 214.29; 171.28); two bars over ⲙⲛⲛ
    (211.30, 212.7; 54.20); ⲯ against ϯ at 8× (210.2/24, 211.24, 212.22/25, 214.1/24).
- Decided 2026-12-24 (pages 215–219, `reading/2026-12-24`, third run):
  - A quire signature printed without a frame and at the upper right (216: a bare ⲑ beside no text; footnote "ⲑ oben rechts gibt das Ende der 9.
    Quaternio an") is a manuscript signature like the framed numeral of 193: `quire Y right plain | ⲑ` (`fw type="signature"` without `rend`, zone at
    the right), the footnote `app quire quire-end` (new id), lemma the quotation, no reading. The framed ⲓ at the upper left of 217 ("… gibt den Anfang der
    10. Quaternio an") is `quire-start` as on 193 (vocabulary variant). Tools: `compile_draft`, `decompile`, `validate`, `layers`, `render_print`,
    `review_images` (`64a6cfa`).
  - A page that prints no running title (219, a chapter opening at the page top; footnote "Die Seitenüberschrift scheint zu fehlen") has no `header`
    row and no `z-header` zone; the footnote is `app header header-missing` (new id), no lemma, no reading (`1199904`).
  - A running title printed with only one of its two diples (215: point, ⲙ̄ⲡⲥⲁϩ, point and the right diple; nothing darker than grey 200 where the left one
    stands) is encoded as printed, without the missing diple; contrast 211, where both diples stand in traces and the full ornament is encoded.
  - "Lies x" that adds letters to a word printed over a line end and divides it differently (216.17 ⲛⲓⲥⲁϫⲛⲟⲩ|ϥⲉ, "Lies ⲛⲓⲥⲁϫⲛⲉ ⲛⲟⲩϥⲉ") → the added letters as
    ⟨⟩ inside the printed word where they complete the first form (ⲛⲓⲥⲁϫⲛ⟨ⲉⲛ⟩ⲟⲩ), the printed word division kept (125.21); the footnote's division in the reading.
  - "Nach x in y ein Loch im Papyrus" (219.5) → `papyrus-hole` (vocabulary variant), lemma the word.
  - A large round point at mid-height at the very start of a line, before the first word (219.21, darkest grey 34) → middle dot `·` (52.12), the first at a
    line start.
  - A letter printed with one leg missing (219.24 ⲛ: diagonal and right stem only) → that letter (105.9, §3.40).
  - A pale point at mid-height after a word space, 6 px before the next word (217.32, grey 153, area 5) → middot written before the word without a space
    (§3.48, 129.29); a two-pixel speck at grey 177 in a word space (217.4) is not encoded (§3.43).
  - Applied, not new: \x/ from "x in y über der Zeile" (215.1, 215.20, 218.16); "Lies" adding the article ⟨ⲧ⟩ (218.22; 214.4) or a final letter (216.8);
    "Lies" removing or replacing a letter (217.1, 218.25) → text as printed; dotted ϣ only with a round dot in the lower bowl (215.7/10/15); join bars below
    50 % on one letter (215.3, 215.10, 217.25, 218.3, 218.14) → the other only; both ≥ 50 % → both (215.6/7/19, 217.2/13, 218.1/28, 219.15/26);
    margin numerals between two title lines → upper line (219.2); :— after a word space at a kephalaion end (216.30, 218.32); "leer" + enlarged letter in
    mid-line (215.11/25, 217.25/31, 218.10/24/27) or ordinary letter (215.5, 218.3/21); blocks at a line start (219.8; 101.9); square Ε read as ⲉ (219.32).
- Decided 2026-12-24 (pages 220–224, `reading/2026-12-24`, fourth run):
  - "Das 3. x in y über der Zeile" (220.2, the third ⲧ of ⲧⲉⲧⲧⲏϭ) names the letter by its count: `\x/` on that letter, as "Das zweite …" (129.27; vocabulary
    variant `68b2f6e`).
  - "Vor x zu ergänzen y?" (222.7) proposes words to supply before x, with a query → `app.conjecture`, lemma x, reading "y x", text as printed (vocabulary variant
    `40196cb`).
  - "N f. x zum zweiten Mal wohl Dittographie" (223.11–12, words printed twice over a line end) → the second occurrence is the surplus, `{…}` on each line (51.30),
    one `dittography` row on the first line, "wohl" in the note; "x vor y wohl fehlerhaft" (223.10, a dotted ⲛ̣ before ⲕⲁⲧⲁ) → «x» and `app.sic` with no reading
    (vocabulary variants `a23f7b8`).
  - Margin numerals of a three-line title level with its middle row (223.19) go on that middle row (200.9–13); with two title lines they stay on the upper row (30.14).
  - A short tick standing clear above an epsilon (224.9 ⲉ̀ⲓⲧⲉ, darkest grey 83) → oblique stroke `ⲉ'` (82.12), the first on this letter.
  - "x in y nachgetragen" for one letter inside a word (224.6: ⲁ in ϫⲓⲟⲩⲁ) → `app.added-later`, lemma x, the word in the note (204.6); text as printed.
  - Applied, not new: a half-tone square Ε read as ⲉ (221.14; 134.8, 219.32); an eta with part of its left leg unprinted (223.21; 105.9); a restored enlarged initial in
    mid-line inside the bracket after an ordinary space, no `%` (221.33; 138.26); words printed in an unexpected spelling kept as printed (220.24 ⲛⲛⲥϩⲓⲁⲙⲉ, 221.8
    ⲁⲗⲁⲁⲩⲉ, 224.20 ⲙⲁⲭϩ̀; 147.31); a lone ϯ̣ at a line end that begins the next line's word (220.29; 70.28); "Lies" adding letters → ⟨⟩ (222.30, 223.20, 224.6,
    224.23), transposing or replacing → text as printed (220.28, 224.11); "x zu streichen" (221.15; 135.19); "x über der Zeile" for the only x of the line (221.22;
    48.20); diples in traces → full ornament (220; 211), a missing left diple → as printed (222; 215); :— written without a space at a kephalaion end (221.17; 120.20);
    a bar over ⲃ set off from its top (222.28; §3.50); join bars measured on the densest row, exactly 50 % → both (220.14, 221.9, 222.13, 222.23, 223.11, 224.23).
- Decided 2026-12-25 (pages 225–229, `reading/2026-12-25`):
  - A small round point standing wholly above the x-height inside a lacuna, between the first and second lost dots (225.30: x559–561, rows 1510–1512, 3 × 3 px,
    darkest grey 91) → the high point `˙` where it stands inside the restoration, `[.˙......]` (76.9 for a sign in a lacuna, 144.28 for the shape); residual risk a speck.
  - A small point above a letter inside a word (225.3: over the upsilon of ⲡⲛⲉⲩ, 4 px, darkest grey 74) is not a sign: `print` note only (189.19).
  - A thick bar in the interline over an abbreviated nomen sacrum at the line end (229.10 [ⲡ]ⲥ̄ⲏ̄ⲣ̄, 12 rows under l. 9, 11 rows above l. 10) → a stroke on the lower
    line's letters by the ≥ 50 % rule (§3.45, 210.31); the restored ⲡ outside its extent stays bare.
  - Applied, not new: "x in y über der Zeile" and "In y ist x über der Zeile nachgetragen" → `\x/` (225.8 ϥⲉ, 225.27 ⲧ; 48.20, 90.3); "Lies x statt y" adding a letter →
    ⟨⟩ with the printed oblique and the bar-less nu kept (225.29 ⲛⲥ̀⟨ⲉ⟩ⲉⲓ; 187.1, 181.29); "Lies ⲙⲏⲣ" → ⟨ⲏ⟩ keeping the printed bar (226.16); "x zu streichen" (229.7; 135.19);
    spellings kept as printed (226.14/26 ⲛϩⲃⲏⲟⲩⲉ; 147.31); half-tone square Ε read as ⲉ (227.9, 227.11, 228.27; 134.8); a dot under an enlarged initial below the window
    (227.19; 159.28); a dot of ⲣ in the bowl right of its descender (225.14) or at the foot right of it (229.8; §3.18); a pale middot before a word (228.4, grey 159; 217.32);
    margin numerals between two title rows → the upper row (228.6; 30.14); two bars over ⲙⲛⲛ / ⲛⲛ (226.17, 229.2; 54.20); join bars at exactly 50 % → both (225.29,
    225.31, 226.11, 226.24, 229.7, 229.24; 65.29); a bar over ⲃ set off by a sparse row (229.21; §3.50); a dotted ⲓ̈ with the dot set off by a blank row (229.26).
- Decided 2026-12-25 (pages 230–234, `reading/2026-12-25`):
  - "x einmal zu streichen" (230.10: ⲛⲓⲕⲁⲧⲏⲭⲟⲩⲙⲉⲛⲟⲥ printed twice in succession over the line end 10/11) strikes one of two occurrences without saying which
    and without naming a dittography → `app.correction` with x as lemma and no reading, on the line the footnote numbers; text as printed (135.19; vocabulary
    variant `0d1d917`). Contrast "Dittographie", which marks one occurrence as `{…}`.
  - A small round point standing wholly above the x-height in a word space is a high point `˙` whatever its greyness (233.2: x988–990, rows 345–347, darkest
    grey 137, 8 px after ⲙ̄ⲡⲓⲥⲧⲟⲥ), as size and greyness do not decide a middle dot (77.31, 125.9); residual risk a speck in the note.
  - A half-tone letter-sized box at a line end whose pixel rows show the stem and a dark top arm set off by a lighter band, with the middle and bottom arms
    merged into one fill (233.21: x1098–1105, rows 1131–1146), is read as the square Ε (ⲉ) when the next line begins a word it completes (ⲉ|ⲧⲉϣⲁϥⲣ̄ⲛⲁⲃⲉ); it
    differs from a block, which shows only a frame (§3.39, 101.9). Residual risk a block, in the note.
  - "Lies x y z" that only adds letters to two printed words (233.13 "Lies ⲕⲁⲧⲁ ⲧⲟⲩⲛⲟⲩ ⲧⲟⲩⲛⲟⲩ" for ⲕⲁ ⲧⲟⲩⲛⲟⲩ ⲟⲩⲛ[ⲟⲩ]) → the added letters as ⟨⟩ word by word
    where each printed word is completed (ⲕⲁ⟨ⲧⲁ⟩ … ⟨ⲧ⟩ⲟⲩⲛ[ⲟⲩ]); the printed word division is kept (125.21).
  - An unnumbered footnote "Über dem Schriftspiegel etwas übergeschrieben" (234) reports something written above the text block, unquoted and not tied to a
    line → `app top top-margin-line` with no lemma and no reading (vocabulary variant `10eab76`; as 198 bottom-lines-added). `validate.py` reserves loc="top"
    for this id, so it is not `added-above` (which needs a line).
  - A pale middle dot standing in a word space 4 px before an opening bracket (234.14 ⲡϩⲉⲡ̣ ·[ⲉⲧⲧⲁ]ϫⲟ, grey 137) → `·` written before the bracket without a
    space (217.32).
  - Applied, not new: "x zu streichen"-type corrections kept as printed; "Lies" adding letters → ⟨⟩ (230.30, 231.13, 231.18, 234.22); footnote ▪ for an added
    letter → `added-above` with ▪ as reading (231.12; 138.30); "x in y über der Zeile" → \x/ (234.15); unexpected spellings kept (231.7 ⲁⲛⲕⲁⲧⲏⲭⲟⲩⲙⲉⲙⲟⲥ; 147.31);
    ϯ at a line start in ekthesis (231.12; 67.11); blurred / half-tone letters read by their strokes (231.23 ⲏ, 232.19 and 233.29 Ε; 134.8); dotted ϣ only with a
    round dot in the bowl (230.5, 233.10, 234.12, 234.15; §3.28); dot of ⲣ right of the descender at grey 113 (232.6; 184.22 boundary); dotted ⲓ̣ set off from the
    stem (234.16, 234.28; 229.26); bars over ⲃ set off from its top (233.9, 234.11; §3.50); margin numerals between two title rows → the upper one (234.26; 30.14);
    two bars over ⲛ̄ⲛ̄ / ⲙⲛ̄ⲛ̄ (230.19, 231.2, 232.15, 234.3; 139.1); join bars at exactly 50 % → both (230.9, 230.16, 232.25, 234.3); "leer" + ordinary or enlarged
    letter (230.11, 230.20, 234.20); oblique on lambda (230.25; 70.19).
- Decided 2026-12-26 (pages 235–239, `reading/2026-12-26`):
  - "Lies x" whose form joins two printed words and replaces a letter (237.15 "Lies ⲡⲓⲥⲉⲓ̈ⲛⲉ" for the printed ⲡⲓⲥⲉⲓ̈ ⲇⲉ, delta → nu) → text as printed, word
    division kept, `app.correction` with the printed words as lemma (89.5, 125.21); only footnotes that add letters change the text.
  - An editors' statement printed indented in the line, with a blank before it and the line's text after a second blank (238.20, 238.21: "abgerieben"
    at x659, 108 px right of the column start, then 129–130 px of blank before ⲙ̣ⲙⲉⲩ / ⲉⲧϭⲣ) → the statement at the line start (`⁅=abraded⁆ % …`): the
    blank before the German word is part of what it describes, so only the blank after it is a `%` (199.12). The position of the word goes in the note.
  - One straight bar over two letters with a third, bare letter after them inside the word (238.3 ⲛ̣̅ⲥ̅ⲧⲗϭⲟ, bar x760–788 covering ⲛ and ⲥ fully) → one
    group bar on the two letters it covers, as printed; and three separate bars inside one word (239.24 ⲧⲙ̄ⲛⲧ̄ⲁϣⲧⲙ̄ⲙⲉ) → each bar on its own letter.
  - A thin raised oblique mark inside a dot run that is paler than grey 120 (238.6: x986–990, rows 523–527, darkest 127) → not encoded (§3.43, 214.5); a
    darker one would be an apostrophe in the run (17.13). Position and greyness in the note.
  - Applied, not new: "Lies x?" with a query → `conjecture`, text as printed (235.1; 39.24); "Lies" adding letters inside a word → ⟨⟩ (237.8 ⟨ⲇⲓ⟩, 239.24
    ⟨ⲛ⟩; 51.26); a square or merged-arm Ε read as ⲉ (235.19/26/29/30, 236.3/20, 237.22; 127.14, 233.21); a round spot above a letter inside a word not a sign
    (235.28; 225.3); thick bars 12–13 rows above ⲛϩ → strokes on the lower line (239.2, 239.15; §3.45); margin numerals level with the middle of a three-line
    title → the middle row (236.9; 223.19), between two title rows → the upper row (239.4; 30.14); bars over ⲃ set off from its top (237.6, 239.13; §3.50);
    ⲝ̀ with a separate stroke (239.13; 133.10); oblique on lambda (237.26, 239.2; 70.19); dot of ⲫ at the foot right of the stem (236.17; 68.7); dot of ϥ at the
    foot right of the descender (239.18; 147.32); letters alone between dots (235.12, 237.16, 238.24/25; 104.12); a dot under ⲓ̈ set off from the stem (236.18);
    dotted ϣ only with a round dot in the bowl (235.13, 237.1, 238.4); ⲯ against ϯ at 8× (236.14/20, 237.28, 238.11, 239.2); join bars at exactly 50 % → both
    (235.3, 235.18); "leer" with an ordinary or enlarged letter after it (235.18, 236.4/21/27, 237.10, 238.7/28, 239.16).
- Decided 2026-12-27 (pages 240–243, `reading/2026-12-27`):
  - A letter at a line end printed in half-tone whose pixel rows at grey < 110 show the left stem, the diagonal and the right stem of nu (241.16 x1213–1229,
    darkest 51; 242.10 x1210–1224, darkest 19), where the next line begins a word it starts (ⲛ|ⲥⲉⲧⲉⲕⲁⲩ, ⲛ|ⲥⲉⲛⲉϩⲥⲉ), is the letter ⲛ, as the half-tone Ε of
    233.21 (134.8); residual risk a block, in the note. It differs from a block, which shows only a frame (§3.39).
  - An initial that opens a sentence in mid-line and is printed larger than the line's letters but smaller than the ekthesis initial of the same page (243.11
    Ⲧⲟⲩⲛⲟⲩⲓ̈ⲉⲧⲛ: cross-bar 41 px wide on rows 712–714, 10 rows above the x-height, against 60 px for Ⲧⲟⲧⲉ in ekthesis; 243.18 Ⲡⲛⲉⲩ, 49 px wide) is encoded as
    enlarged (`^x`): the test is height above the x-height and width against the ordinary letter, not equality with the ekthesis initial. The blank before it is
    measured over the full letter height (76.31): 20 px and 9 px → ordinary spaces, no `%`.
  - Applied, not new: "x in y über der Zeile" whose lemma lacks the printed conjugation prefix (243.27 ⲟⲩⲁⲑⲟⲩ for ⲛⲥⲉⲟⲩⲁⲑⲟⲩ) → `\x/` in the printed word, the whole
    printed word as app lemma (100.25); "Lies" adding a letter → ⟨⟩ (240.15 ⟨ⲧ⟩ⲕⲗⲟⲟⲗⲉ, 241.12 ⲧⲟⲩⲛⲁⲧⲱⲙ⟨ⲧ⟩, 241.17 ⲛⲁ⟨ⲣ⟩ⲭⲱⲛ; 51.26, 120.31); a raised line-end bar
    running beyond the last letter (240.1 ⲛⲯⲩⲭⲓⲕⲟ̄, 242.8 ⲉⲩⲟⲩⲁϫ̄; 126.10); a bar over the line-end omega of an abbreviated final nu (243.20 ⲛⲓ[ⲁⲣ]ⲭ̣ⲱ̄; 103.3);
    thick interline bars over ⲛⲥ at a line start (240.24, 241.20; §3.45); three separate bars in ⲡⲣⲙ̄ⲛ̄ⲃⲣ̄ⲣⲉ (240.4; 239.24); join bars at 50–60 % → both
    (240.23, 241.27, 241.28, 242.22, 243.3, 243.18) and below 50 % → the other only (240.28, 241.17, 241.21); ⲡⲛϫⲁⲓ̈ⲥ without a bar (243.12; 125.3); dotted ϣ
    only with a round dot in the bowl (241.22, 243.5, 243.23; §3.28); ⲯ against ϯ at 8× (240.1); letters alone between dots (241.1, 241.13, 242.11/12/16/21,
    243.19; 104.12); bare `[` at a line end (241.6, 242.29, 242.30; 80.22); "abgerieben" at a line end (242.15); "leer" + ordinary letter (240.7, 240.22,
    243.13) or enlarged letter (242.23, 243.16); :— after a word space at a kephalaion end (240.12; 183.9); margin numerals between two title rows → the upper
    row (240.14; 30.14); an enlarged Ⲧ at a line start in line with the column, not ekthesis (240.25; 113.5); an omicron with a gap in its side (243.20; 105.9);
    spellings kept as printed (243.22 ⲛ̄ⲥⲉⲁⲙⲕⲟⲩ, 242.14 ⲡⲡⲁⲡⲟⲩⲁⲓ̈ⲛⲉ; 147.31); a point above a letter inside a word (243.29; 225.3); pale spots not encoded (240.18,
    242.6, 243.7; §3.43).
---

## 5. Environment notes

- Windows, 2026-12-15: if user-site NumPy conflicts with Anaconda SciPy, `python -s -X utf8` worked for `measure.py`
  and `dotsheet.py`. Use `python -X utf8` for rendering (Playwright in user site), compilation, validation and layers.
  No package change needed. If a viewer reports an image limit, a successful crop command is not a visual check.

- Python with the needed packages: `/usr/local/bin/python3.13` (plain `python` is 3.11 without lxml). Alternative
  used on 2026-11-14: `python -m pip install lxml numpy scipy pillow playwright==1.63.0` for 3.11 — 1.63.0 matches
  the preinstalled `/opt/pw-browsers` Chromium build (1243), so no symlinks are needed.
- Playwright's bundled Chromium build differs from the installed one: create a directory with symlinks
  `chromium-<expected>` and `chromium_headless_shell-<expected>` pointing at `/opt/pw-browsers/*-<installed>`
  and export `PLAYWRIGHT_BROWSERS_PATH` to it (expected build is printed by
  `python -c "from playwright.sync_api import sync_playwright as s; p=s().start(); print(p.chromium.executable_path)"`).
- Page images live in `data/kephalaia/scans/keph_pNNN.jpg` (git-ignored; moved there from
  `output/projects/kephalaia_v2/coptic/images/` on 2026-12-10, see §6). `model.IMAGES` points at that folder and every
  `<graphic url>` in `data/kephalaia/epidoc/` was rewritten to it. Earlier entries in this log still mention the old path.
- Drive: search by exact file name; the folder has duplicates in a subfolder — use the copy whose parent is
  `1OIO3H2-nzmgHsSnNAEXyrDRmsL7BaEwi`. `download_file_content` results are too large for context and are saved
  to a tool-results file; decode the base64 `content` field from that file. Check 1553×2258 (pp. 010–244; the
  second-volume scans are 1700×2200, see §2).
- `gh` is restricted to search; open PRs with the GitHub MCP tool.
- 2026-11-15 (second run): the worker process restarted in the middle of p. 044; drafts, images, scratch scripts and
  installed packages survived, and work went on from the draft. Write each line to the draft right after viewing it, so a
  restart loses nothing.
- Pillow: if `from PIL import Image` fails with "cannot import name '_imaging'", the Debian copy in
  /usr/lib/python3/dist-packages is shadowing pip's; `python -m pip install --ignore-installed pillow` fixes it (2026-11-14).
- 2026-11-16: `lxml`, `scipy` and `playwright==1.63.0` had to be installed for `python` (3.11) again, and Pillow with
  `--ignore-installed`. The worker restarted once (during p. 054, after a usage-limit pause); drafts, images and installed
  packages survived and work went on from the draft.
- 2026-11-17: as on 2026-11-16, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with
  `--ignore-installed`. No restart. A scratch helper (pixel-row bar extents and x-height ink columns per line) was used for
  the ≥ 50 % stroke rule; it is not part of the repository tools.
- 2026-11-18: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with
  `--ignore-installed`. No restart. Scratch helpers (not in the repository): pixel-row bar extents with x-height ink columns
  (≥ 50 % rule), and a dilated blob finder at grey < 140–160 for the pale p. 062 (§3.27).

- 2026-11-20: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`.
  No restart. One Drive download timed out (p. 074) and succeeded on the second call. Scratch helpers (not in the repository): per-line
  dot/bar/ink-column listing with per-letter bar coverage, and a scan for small blobs inside a letter's box (dotted-ϣ candidates).

- 2026-11-19: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with
  `--ignore-installed`. No restart. Scratch helpers (not in the repository): per-line dot/bar/glyph-box listing, pixel-row bar extents
  with x-height ink columns (≥ 50 % rule), and a word-gap check that ignores dot neighbours.

- 2026-11-21: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. No
  restart. Scratch helpers (not in the repository): per-line glyph columns / dots / bar extents with per-letter coverage, and per-row bar
  extents for the ≥ 50 % rule.

- 2026-11-22: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. No
  restart. Images 081–085 downloaded from Drive (1553×2258). Scratch helpers (not in the repository): per-line glyph columns / dots / bar
  extents with per-letter coverage, per-row bar extents, and blank widths over the full letter height.
- 2026-11-25: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. No
  restart. Images 086–090 downloaded from Drive (1553×2258; the connector saved each to a tool-results file, copied into place). Scratch
  helpers (not in the repository): per-line glyph columns / dots / bar extents with per-letter coverage, and per-row ink extents.
- 2026-11-26: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. Images 091–095
  downloaded from Drive (1553×2258; saved by the connector to tool-results files and copied into place). The worker restarted once (during p. 095,
  after its first compile); drafts, images and packages survived and work went on from the draft. Scratch helpers (not in the repository): per-line
  glyph columns / dots / bar extents with per-letter coverage, and per-row ink runs at a chosen grey threshold.
- 2026-11-27: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. Images 096–100 downloaded
  from Drive (1553×2258; saved by the connector to tool-results files and copied into place). No restart. Scratch helpers (not in the repository): per-line glyph
  columns / dots / bar extents with per-letter coverage, per-x ink counts and per-row ink runs for the ≥ 50 % rule, and a three-strip 4× zoom wrapper.
- 2026-11-28: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. Images 101–105 downloaded from Drive
  (1553×2258; saved by the connector to tool-results files and copied into place). No restart. Scratch helpers (not in the repository): per-line glyph columns / dots /
  bar extents with per-letter coverage, an ASCII pixel map at a chosen grey threshold, a crop-sheet builder for ϣ checks and a three-strip 3.6× zoom wrapper.
- 2026-11-30: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. Images 106–110 downloaded from Drive
  (1553×2258; saved by the connector to tool-results files and copied into place). The run spanned two days (started 2026-11-28, finished 2026-11-30); drafts and images
  survived. Scratch helpers (not in the repository): per-line glyph columns / sub-baseline blobs / bar extents with per-letter coverage, ASCII pixel maps, crop sheets
  and a strip+measure wrapper.
- 2026-12-02/03: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. Images 116–120 downloaded from
  Drive (1553×2258; saved by the connector to tool-results files and copied into place). The worker restarted once (after the review image of 120, before its commit); files and
  packages survived. Scratch helpers (not in the repository): per-line glyph columns / low blobs / bars, bar coverage per glyph column (`cov.py`), ASCII pixel maps, ϣ crop sheets,
  a word-against-ink-columns check over the five pages.
- 2026-12-03: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. Images 121–125 downloaded from Drive (1553×2258; saved by the connector to tool-results files and copied into place). No restart. Scratch helpers (not in the repository): 4× three-strip sheets with page-x ticks, per-line glyph columns in a detected x-height band, bar coverage per letter column at a chosen grey threshold (`cov`), ASCII pixel maps, ϣ lower-zone sheets, and a word-against-ink-columns check that writes a 5× sheet of every flagged word.
- 2026-12-04: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. Images 126–130 downloaded from Drive (1553×2258; saved by the connector to tool-results files and copied into place). No restart. Scratch helpers (not in the repository): 4× three-strip sheets with page-x ticks, x-height band centres for the line y-values, per-line glyph columns / low blobs / bars, bar coverage on the densest row (`covl`), ASCII pixel maps, a dilated dot finder at grey < 175, crop sheets, and a word-against-ink-columns check.
- 2026-12-01/02: as before, `lxml`, `scipy` and `playwright==1.63.0` installed for `python` (3.11) and Pillow with `--ignore-installed`. Images 111–116 downloaded
  from Drive (1553×2258; saved by the connector to tool-results files and copied into place). The worker restarted once (during 116, which is not part of this
  run); drafts and images survived. Scratch helpers (not in the repository): per-line glyph columns / dots / bar extents, bar coverage on the densest row,
  ASCII pixel maps, crop sheets, a word-against-ink-columns check.
- 2026-12-07: `python` is now 3.13 (`/usr/local/bin/python`); `lxml`, `numpy`, `scipy`, `pillow` and `playwright==1.63.0` installed for it with pip, no
  `--ignore-installed` needed. Images 131–135 downloaded from Drive (1553×2258; saved by the connector to tool-results files and copied into place). No restart.
  The vocabulary JSON is edited line by line (sed), never re-dumped with `json.dump`, which reformats the whole file. Scratch helpers (not in the repository): 4×
  three-strip sheets with page-x ticks plus per-line glyph columns / low blobs / bars, bar coverage on the densest row (`cov`), ASCII pixel maps, x-height band
  centres, and a word-against-ink-columns check.
- 2026-12-08: `python` is 3.13; `lxml`, `numpy`, `scipy`, `pillow` and `playwright==1.63.0` installed with pip (scipy was missing). Images 136–140 downloaded from
  Drive (1553×2258; saved by the connector to tool-results files and copied into place). No restart. Scratch helpers (not in the repository): 4× three-strip sheets
  with page-x ticks plus per-line glyph columns / low blobs / bar coverage, ASCII pixel maps, crop sheets, a ⲃ-top check and a word-against-ink-columns check.
- 2026-12-09 (pilot, worktree `temp/kephalaia_reading/parallel-2026-12-09/b01`): Windows, PowerShell; `C:\ProgramData\anaconda3\python.exe` (3.12.7) with lxml,
  numpy, scipy, Pillow, playwright already present. `PYTHONUTF8=1` and a UTF-8 console are needed for Coptic output. Images 141–145 were already local
  (1553×2258). Drafts and evidence under `temp/kephalaia_reading/` of the worktree. Scratch helper `temp/kephalaia_reading/helpers/h.py` (not a repository
  tool): per-line glyph columns (`cols`), 4× strip sheets with page-x ticks (`sheet`), ASCII pixel maps (`pix`) and 8× crop grids (`grid`).
- 2026-12-10 (integration): same Windows Python environment; no packages or browser settings changed. `model.py` and `decompile.py` now round-trip the printed
  cross-hatching glyph `▨` as `hatching`, required on pp. 157–158.
- 2026-12-10 (p. 165 follow-up): `model.lines_of` now preserves explicitly numbered `<lb>` markers with no line content, so empty numbered lines remain in the
  print and review layers without being encoded as `vac.`.
- 2026-12-10 (pp. 177–181, `reading/2026-12-10`): Linux container; `python` is 3.13 (`/usr/local/bin/python`), `scipy` installed with pip (`lxml`, `numpy`,
  `pillow`, `playwright==1.63.0` present). Images 177–181 downloaded from Drive (1553×2258; saved to tool-results files and copied into place). The worker
  restarted once (after the review image of 181, before its commit); files survived. Scratch helpers (not in the repository): 4× three-strip sheets with page-x
  ticks (shifted right on even pages), per-line glyph columns / bars with per-column coverage / low blobs, ⲃ row profiles, ASCII pixel maps, 8× crop grids and a
  word-against-ink-columns check.
- 2026-12-24 (pp. 205–209, `reading/2026-12-24`): Linux container; `python` is 3.13; `scipy` and `playwright==1.63.0` installed with pip (`lxml`, `numpy`,
  `pillow` present). Images 205–209 found on Drive only in the subfolder (parent `1gR4tbVKzi5yCtx1FY6ZSSbSa3ooF1mht`), not directly in
  `1OIO3H2-nzmgHsSnNAEXyrDRmsL7BaEwi`; downloaded to tool-results files and copied to `data/kephalaia/scans/` (1553×2258). No restart. Scratch helper (not in the
  repository): 4× three-strip sheets with page-x ticks, per-line glyph columns / low blobs / bar coverage on the densest row, ASCII pixel maps, 8× crop grids.
- 2026-12-24 (pp. 210–214, `reading/2026-12-24`, second run): Linux container; `python` 3.13; `scipy` and `playwright==1.63.0` installed with pip again. Images
  210–214 again only in the Drive subfolder (parent `1gR4tbVKzi5yCtx1FY6ZSSbSa3ooF1mht`); copied from the tool-results files to `data/kephalaia/scans/` (1553×2258).
  A usage-limit pause interrupted p. 213 after l. 8; the draft and images survived and work went on from the draft. Scratch helpers (not in the repository): 4×
  three-strip sheets with page-x ticks, glyph columns / low blobs / bar coverage on the densest row, ⲃ row profiles, ASCII pixel maps, lower-zone sheets, a
  word-against-ink-columns check.
- 2026-12-24 (pp. 215–219, `reading/2026-12-24`, third run): Linux container; `python` 3.13; `scipy` and `playwright==1.63.0` installed with pip again. Images
  215–219 again only in the Drive subfolder (parent `1gR4tbVKzi5yCtx1FY6ZSSbSa3ooF1mht`); copied from the tool-results files to `data/kephalaia/scans/`
  (1553×2258). No restart. Scratch helpers (not in the repository): 4× three-strip sheets with page-x ticks, glyph columns / low blobs / bar coverage, ASCII
  and numeric pixel maps, 6× tile sheets, lower-zone sheets, a word-against-ink-columns check (unreliable on 219, whose text column starts at x583).
- 2026-12-24 (pp. 220–224, `reading/2026-12-24`, fourth run): Linux container; `python` 3.13; `scipy` and `playwright==1.63.0` installed with pip again. Images
  220–224 again only in the Drive subfolder (parent `1gR4tbVKzi5yCtx1FY6ZSSbSa3ooF1mht`); copied from the tool-results files to `data/kephalaia/scans/` (1553×2258). The
  worker restarted once (during p. 222, after l. 6); the drafts, images and packages survived and work went on from the draft. Scratch helper (not in the repository):
  4× three-strip sheets with page-x ticks, glyph columns / low blobs / bar rows, ASCII pixel maps, 6–8× tiles, crop grids, lower-zone sheets.
- 2026-12-25 (pp. 225–229, `reading/2026-12-25`): Linux container; `python` 3.13; `scipy` and `playwright==1.63.0` installed with pip (`lxml`, `numpy`, `pillow`
  present). Images 225–229 again only in the Drive subfolder (parent `1gR4tbVKzi5yCtx1FY6ZSSbSa3ooF1mht`); copied from the tool-results files to `data/kephalaia/scans/`
  (1553×2258). No restart. Scratch helpers (not in the repository): 4× three-strip sheets with page-x ticks, glyph columns / low blobs / bar coverage, ASCII pixel maps,
  6–10× tiles, lower-zone sheets, a word-against-ink-columns check.
- 2026-12-25 (pp. 230–234, `reading/2026-12-25`, second run): Linux container; `python` 3.13; `scipy` and `playwright==1.63.0` installed with pip. Images
  230–234 again only in the Drive subfolder (parent `1gR4tbVKzi5yCtx1FY6ZSSbSa3ooF1mht`); copied from the tool-results files to `data/kephalaia/scans/` (1553×2258).
  No restart. Scratch helpers (not in the repository): 4× three-strip sheets with page-x ticks, glyph columns / low blobs / bar coverage, row runs, ASCII pixel maps,
  8× tiles, lower- and upper-zone sheets, a word-against-ink-columns check.
- 2026-12-26 (pp. 235–239, `reading/2026-12-26`): Linux container; `python` 3.13; `scipy` and `playwright==1.63.0` installed with pip (`lxml`, `numpy`,
  `pillow` present). Images 235–239 again only in the Drive subfolder (parent `1gR4tbVKzi5yCtx1FY6ZSSbSa3ooF1mht`); copied from the tool-results files to
  `data/kephalaia/scans/` (1553×2258). No restart. Scratch helpers (not in the repository): 4× three-strip sheets with page-x ticks, glyph columns / low blobs /
  bar coverage, ASCII pixel maps, 5–8× tiles, tile sheets of every descender letter (ϣ check) and every tall letter (ⲃ and numeral bars), a word-against-ink-columns check.
- 2026-12-27 (pp. 240–243, `reading/2026-12-27`): Linux container; `python` 3.13; `scipy` and `playwright==1.63.0` installed with pip (`lxml`, `numpy`,
  `pillow` present). Images 240–243 again only in the Drive subfolder (parent `1gR4tbVKzi5yCtx1FY6ZSSbSa3ooF1mht`); copied from the tool-results files to
  `data/kephalaia/scans/` (1553×2258). No restart. Scratch helpers (not in the repository): 4× three-strip sheets with page-x ticks, glyph columns / low blobs /
  bar coverage, ASCII pixel maps, 5–8× tile grids, lower-zone sheets, a word-against-ink-columns check.
---

## 6. Session log

- **2026-11-13** — Routine run: read 015–019 (PR #3, merged). 018 and 019 later found to have many dot-count,
  dot-placement, stroke and letter errors (see §3).
- **2026-11-14** — Audited and corrected 019 (`67f95ca`) and 018 (`ea5025b`) on
  `claude/optimistic-galileo-sykil7`. Created this ledger.
- **2026-11-14** — Routine run: read 020–024 (PR #4). Same day, after the ledger was introduced, re-read all five
  pages line by line at 4× (three overlapping strips per line). Letters, gap counts and strokes held; six dotted ϣ
  had been dismissed as ϣ tails and were corrected (020 l.32, 021 l.23, 022 ll.28/31, 023 ll.20/22/24). German
  brace notes now carry one note row per line. All five pages marked audited.
- **2026-11-14** — Editorial layer: built `data/kephalaia/editorial_vocabulary.json` (German formula → id, meaning,
  judgement), `decompile.py` (TEI → draft, exact round trip on all 19 pages), gap tokens `⁅=ID⁆`, apparatus rows,
  commentary categories, `⟦ ⟧`, and `editorial` / `apparatus` layer tables. Migrated all 19 pages from the page images'
  footnotes: 139 statements, 46 apparatus entries; 88 free-text inline notes and the brace/"See l." rows removed.
  Two encoding errors fixed on the way: 15.16 expunction (was surplus), 19.7 uncounted loss inside brackets (was
  missing).
- **2026-11-14** — Routine run (second): read 025–029 on `reading/2026-11-14`. All five validate "ok"; reconcile flags
  explained by dots at line-centre height or of area < 6 (positions in the page notes). Problems: `reconcile` crashes
  on uncounted gaps (wrapper used, see §2); `measure.py` strokes overstates coverage when a bar touches the line above
  — 025 l. 4 corrected by pixel measure in a separate commit (`aa56f9c`). Dotted ϣ accepted after zoom: 026 ll. 3, 5;
  027 l. 9; 028 ll. 12, 23, 29; 029 l. 28. No pages skipped; images downloaded from Drive (1553×2258).
- **2026-11-14** — Routine run (third): read 030–034 on `reading/2026-11-14` (branched from main after PR #6). All five
  validate "ok". Reconcile flags explained: dots of area < 6 (031 l. 33, 034 l. 4), a dot inside a letter's box (030 l. 13 ⲃ̣,
  031 l. 8 dotted ϣ), restored dotted letters (030 l. 18 [ⲉ̣]), printed punctuation (030 l. 11 colon, 034 l. 12 point) and letter
  feet below the zone centre in a title line (034 l. 15). `reconcile` still crashes on uncounted gaps (032); run through the
  same scratch wrapper (quantity None → 0). Dotted ϣ accepted after 8× comparison: 031 l. 8, 033 l. 23. Images downloaded from
  Drive (1553×2258). Environment: Pillow had to be reinstalled with `pip install --ignore-installed pillow` (the Debian copy in
  /usr/lib/python3/dist-packages shadowed it and failed to import `_imaging`). No pages skipped.
- **2026-11-14** — Governance cleanup (with the user): the ledger decides and records decisions instead of leaving
  suggestions. §2 emptied of "consider …" items; their decisions moved to §3/§4. `measure.py reconcile` fixed (uncounted
  gaps count as 0; output on 032 identical to the scratch wrapper). Vocabulary: German variants added to `destroyed`,
  `app.conjecture`, `app.expunged` (ids unchanged; all 29 pages validate "ok"). Skill: ledger precedence, pixel-row
  stroke rule, dotted-ϣ sheet, reconcile flag list (the "ϣ tail" excuse removed).
- **2026-11-15** — Routine run: read 035–039 on `reading/2026-11-15`. All five validate "ok". Reconcile flags explained:
  a fragment of "leer" (035.24), cut marginal numerals in title lines (036.28, 037.29), a dot below the zone (037.14), a
  dot joined to ϥ (038.23), a dot of area 3 (039.32). Dotted ϣ accepted after 8× comparison: 039 ll. 26, 31; none on
  035–038. Errors caught before commit by the print preview and new checks: 037.26 doubled letter at the strip join,
  038.4 invented ϯ at the strip join, 038.32 false word division; 035–037 blank-width notes corrected to measured values
  in a separate commit (`b12393c`, notes only). Tool: `measure.py spaces` and `joins` (`4f320c5`); skill step 7a
  (`9a66f59`); vocabulary: "sic für", "sic, lies", "lies …?" (ids unchanged). All 33 pages re-validated "ok" after each
  change. Images downloaded from Drive (1553×2258); Pillow again needed `--ignore-installed`. No pages skipped.
- **2026-11-15** — With the user, after PR #8: printed signs that were in notes only (apostrophe 27.1, colons 30.11/36.26,
  blocks 31.28/33.20, point 34.12, cross 39.19) are now encoded as `<g>` signs (`b5dbb19` tool, `bd28e3f` pages; no
  letter changes) and listed by `signs.py`; new §7 register with open questions; the user's observation that the Coptic
  was drawn by hand with templates is recorded there. `decompile.py` fix (`f0787af`): "[x(?)][y]" (27.12) had been
  merged into one restoration; decompile → compile is now identical on all 34 pages. While measuring 33.20 a reading
  error was found and corrected (`116d554`): ⲉⲧϫⲏϥ, not ⲉⲧϩⲁⲥϫⲏϥ; 033 moves to the front of the audit queue (§2).
  Images 027, 030, 031, 033, 034 downloaded from Drive (1553×2258). All pages validate "ok".
- **2026-11-15** — Routine run (second): read 040–044 on `reading/2026-11-15`. All five validate "ok"; all 39 pages
  re-validated after each vocabulary change. Reconcile flags explained: dots at line-centre height (042.12–18, 043.21,
  044.15/29/30/32/34), dots of area < 6 (042.3, 043.18), dots joined to ⲓ or ϩ (043.17, 044.22), dots at the foot of the
  zone (041.14/30, 043.1/23), margin and line numerals (042.25, 043.23, 044.12/19), German umlauts (044.5). Dotted ϣ
  accepted after 8–10× comparison: 041.13, 042.29, 043.2; none on 040, 044. Caught before commit: 040.10 a dot written
  under ⲉ that belongs to ⲥ (14×); 043 page number had been given strokes (frame bars; fixed in `12d1ea7`). Vocabulary:
  six German variants and one new id (`illegible-abraded`), each in its own commit (`da8be69`, `d07f18b`, `9775ee6`,
  `d6ba4f4`, `c01ac36`, `c237d59`). Method: §3 items 17–19; encoding decisions in §4 (2026-11-15). Images downloaded from
  Drive (1553×2258). No pages skipped. The worker restarted once during 044 (see §5).
- **2026-11-15** — Routine run (third): read 045, 046, 047, 048, 050 on `reading/2026-11-15` (049 was read before as a pilot
  page). All five validate "ok"; all 44 pages re-validated after the vocabulary change. Reconcile flags explained: dots of area
  < 6 or below the ink threshold (most of 046–048, 050), dot rows at the zone centre, umlauts of German statements (046.22,
  046.26, 047.34), feet of marginal numerals (046.14), a dotted restored letter (046.17). Dotted ϣ accepted after 8× comparison:
  046.16, 050.25; none on 045, 047, 048. Caught before commit by the print preview: 050.2 ⲁⲣⲱⲟⲩ → ⲁⲣⲱⲩ, 050.11 a dot run one
  short. Vocabulary (`8b33497`): new ids `destroyed-traces`, `destroyed-traces-faint`; German variants "nur geringe Spuren"
  (traces) and "die Spuren scheinen nicht recht zu … zu passen" (rejected). Method §3 items 20–21; encoding decisions in §4.
  No new sign types. Images downloaded from Drive (1553×2258); Pillow again needed `--ignore-installed`. No pages skipped.

- **2026-11-16** — Routine run: read 051–055 on `reading/2026-11-16`. All five validate "ok"; all 49 pages re-validated after the
  vocabulary change (`dd7e92e`: new ids `erasure`, `written-small`; variants for added-above and conjecture; correction
  judgement for "Lies x statt y"). Reconcile flags explained: dot rows at the zone centre, dots of area < 6 or below the ink
  threshold (most of 055, a pale page), margin numerals (052.24, 053.2/12/32), tails of ϩ (055.13/30), a dotted letter inside
  the surplus (051.31). Caught before commit: 054.29 dot run one too many and 055.28 one too few at the strip join (§3.23).
  Dotted ϣ accepted after 8× comparison: 051.9, 052.12, 053.8, 053.29, 054.27; none on 055. Kephalaion 17 opens 55.16; kephalaion 16
  ends 55.15 with no end sign (dots + "leer"). Method §3 items 22–23; decisions §4 (2026-11-16). No new sign types. Images
  downloaded from Drive (1553×2258). No pages skipped.

- **2026-11-17** — Routine run: read 056–060 on `reading/2026-11-17`. All five validate "ok"; all 61 pages re-validated after
  each tool/vocabulary change. Tool (`dd6ac9d`): new sign type `high-point` in `model.SIGNS`/`decompile.SIGNS` and the skill's
  sign table (58.29). Vocabulary (`a2e293c`): "… fraglich" → `app.conjecture` (id unchanged). Reconcile flags explained: dot rows
  at the zone centre (056.16/18/33, 057.14, 059 most lines, 060.1/10), dots of area < 6 (060 ll. 2–11, 059.19), dots joined to ⲓ,
  ϥ or ϩ (057.17/26, 059.5/27), feet of ⲙ/ϭ (056.1), margin numerals (057.28, 060.14), a fragment of ⲓ (060.24). Caught by reconcile
  before commit: dotted ϣ 56.5 and 58.7, ϥ̣ 58.31, ⲓ̣ 59.12, a run of 13 not 12 (56.34). Dotted ϣ accepted after 8× comparison:
  056.5, 057.25, 058.2, 058.5, 058.7, 058.30; none on 059, 060. Kephalaion 17 ends 057.32 (dots, page end) and 18 ends 060.12
  (dots) with no end sign; 18 opens 58.1, 19 opens 60.13. Method §3 items 24–25; decisions §4 (2026-11-17). Images downloaded from
  Drive (1553×2258). No pages skipped.

- **2026-11-18** — Routine run: read 061–065 on `reading/2026-11-18`. All five validate "ok"; all 60 pages re-validated after each
  tool/vocabulary change. Tool (`4b0a62c`): new sign type `loop-mark` (62.27) in `model.SIGNS`/`decompile.SIGNS` and the skill's
  sign table. Vocabulary (`a2fff82`): new id `app.page-condition` (62.1); (`b253242`): new id `ed.blank-probable` (64.32) and
  "wie im Boh." as a variant of `app.parallel` (64.22). Reconcile flags explained: dots of area < 6 or below the ink threshold (most of
  062, a pale page; 061.1; 063.10–13; 064.22–31; 065.1–11), dot rows at the zone centre (061.3–7, 061.25, 064.34, 065 title lines),
  margin numerals (061.2/12, 063.20, 064.14, 065.29), pieces of German (061.16, 062.29/31, 064.32, 065.19/24), a bowl dot inside ϣ
  (062.23/26, 063.17), dots joined to ϥ or ⲣ (062.18, 065.23). Caught before commit: a dot under ⲩ missed at 61.28 (reconcile), a run of
  15 written as 14 at 65.31 (reconcile). Dotted ϣ accepted after 8× comparison: 062.23, 062.26, 063.17; none on 061, 064, 065.
  Kephalaion 19 ends 063.18 (dots), 20 ends 064.12 ("leer"), 21 ends 065.13 (ϣⲁ ⲁⲛⲏϩⲉ + "leer"), none with an end sign; 20 opens
  63.19, 21 opens 64.13, 22 opens 65.14. Method §3 items 26–28; decisions §4 (2026-11-18). Images downloaded from Drive (1553×2258).
  No pages skipped.

- **2026-11-19** — Routine run: read 066–070 on `reading/2026-11-19`. All five validate "ok"; all 64 pages re-validated after the
  vocabulary change (`3c01ab9`: new id `app.grammar`, "Qual. zu", 68.25). Reconcile flags explained: dot rows at the zone centre (most
  flags on every page), dots of area < 6 (068.1–3, 068.12, 070.3/5), dots below the zone window (066.11, 069.25/29), pieces of "leer"
  (067.3/30, 069.16), margin numerals (069.22, 070.2), a detached stroke end (068.29), a dotted restored letter (070.14). Caught before
  commit: 069.29 ⲛⲛⲉⲙⲉⲩ → ⲛⲉⲙⲉⲩ (letter read twice at the strip join, found on the print preview; §3.29), 070.24 a space before a
  bracket set close to ϩ. Dotted ϣ accepted after 8× comparison: 067.5, 067.29, 069.17, 070.28; none on 066, 068. Kephalaion 22 ends
  066.27 (dots) and 23 ends 070.7 (dots + "leer"), neither with an end sign; 23 opens 66.28, 24 opens 70.8. Method §3 items 29–30;
  decisions §4 (2026-11-19). No new sign types (one more block, 68.4). Images downloaded from Drive (1553×2258). No pages skipped.

- **2026-11-20** — Routine run: read 071–075 on `reading/2026-11-20`. All five validate "ok"; all 69 pages re-validated after the
  vocabulary change (`b54413c`: variants "üb. d. Zeile" and "Über dem … noch ein …" → `added-above`, "Qual. von" → `grammar`; ids
  unchanged). Reconcile flags explained: dot rows at the zone centre (most flags on every page), dots of area < 6 (075.1/7/15, 074.26),
  margin numerals (073.20/23/28/29, 075.32), the "?" point (071.8), dotted restored letters (071.24, 073.8), the block sign (075.8).
  Caught before commit: 073.24 ⲥⲉϩⲱⲟⲩ → ⲥⲉϩⲱⲩ (print preview), 074.29 a dot under ⲣ the page does not print (reconcile), 073.22 a dot
  under ⲗ ruled out at 8×. Dotted ϣ accepted after 8× comparison: 073.22, 074.3, 075.29, 075.30; none on 071, 072. Kephalaion 24 runs
  through all five pages (opened 70.8); new sections open after "leer" or in ekthesis with enlarged letters, five times with Ⲡ on 075.
  Method §3 items 31–32; decisions §4 (2026-11-20). No new sign types (two more blocks, one more middle dot). Images downloaded from Drive
  (1553×2258). No pages skipped.

- **2026-11-21** — Routine run: read 076–080 on `reading/2026-11-21`, branched from `reading/2026-11-20` because PR #15 (071–075) was still
  open and unmerged (076 continues from 075). All five validate "ok"; all 74 pages re-validated after the vocabulary change (`1e8247c`: new
  id `smeared-wholly`; variants "unbekannt" / "Bedeutung von … unbekannt" → `sic`, "Lies wohl" → `conjecture`). Reconcile flags explained:
  dot rows at the zone centre (076.1/3/12, 078.13/18, 079.31, 080.12/13/16/21/23), margin numerals (076.15/27, 077.3/5/15/23, 079.3/14/29),
  the German statement in the title lines (076.16), dots below the zone window (077.1/21), dots of area < 6 (077.30, 078.3/4, 080.5/10),
  a detached stroke end (080.11). Caught before commit: 080.30 "ⲡⲁⲧⲁⲏⲣ" → ⲡⲁⲏⲣ (half a ⲡ at the strip edge read as ⲧ; glyph boxes, §3.33).
  Dotted ϣ accepted after 8× comparison: 077.21, 078.3, 079.8, 079.19, 079.23, 079.28 (two), 080.10; none on 076. Kephalaion 24 ends 076.14
  ("leer"), 25 ends 076.25, 26 ends 077.21, 27 ends 079.12 (ϣⲁ ⲁⲛⲏϩⲉ + "leer"), none with an end sign; 25 opens 76.15, 26 opens 76.26,
  27 opens 77.22, 28 opens 79.13. Method §3 item 33; decisions §4 (2026-11-21). No new sign types (one more apostrophe, one more middle
  dot). Images downloaded from Drive (1553×2258). No pages skipped.

- **2026-11-22** — Routine run: read 081–085 on `reading/2026-11-22`. All five validate "ok"; all 85 pages re-validated after the
  vocabulary change (`5af5d7b`: variants "Lies … oder …" → `conjecture`, "Über … zwischen den Zeilen" → `added-above`; ids unchanged).
  Reconcile flags explained: dots at the zone centre (most flags), dots of area < 6 (081.24, 082.14/15/28, 084.12/16/21, 085.2), dots cut
  by the lower edge of the zone window (081.26, 082.1/20/21/24/31, 083.9/14), margin numerals (081.22), pieces of "leer" (081.28, 082.27,
  084.20, 085.29), broken letter feet (081.9, 084.14, 085.27/30). Caught before commit: 082.29–34 missing from the draft (review image;
  §3.34); 084.4 and 085.8/17 footnotes first left unencoded (print preview); 084.34 bracket note corrected (closer printed). Dotted ϣ
  accepted after 8× comparison: 083.28, 085.16, 085.22, 085.33; none on 081, 082, 084. Kephalaion 28 ends 081.20 (ϣⲁ ⲁⲛⲏϩⲉ + "leer"),
  29 ends 083.16 ("leer"), 30 ends 084.4, 31 ends 085.18, none with an end sign; 29 opens 81.21, 30 opens 83.17, 31 opens 84.5, 32 opens
  85.19. Method §3 items 34–35; decisions §4 (2026-11-22); new open item ϯ/ⲯ (§2). No new sign types (one more block, 83.5). No pages
  skipped.

- **2026-11-25** — Routine run: read 086–090 on `reading/2026-11-25`. All five validate "ok"; all 90 pages re-validated after each tool and
  vocabulary change. Tool (`970e4ef`): `render_print.py` crashed on a line carrying only a right margin numeral (87.32, itself a misreading: corrected after review in `5861df0`, both numerals on l. 31); the guard stays. Vocabulary:
  new ids `app.margin-addition` (`6aadda7`, 87.4) and `app.number-position` (`32af5da`, 89.1); variants for `added-above`, `uncertain`,
  `uncertain-strongly` (`05bc744`). Reconcile flags explained: dot rows at the zone centre (most flags), dots of area < 6, letter pieces in
  the x-height band (086.2–5, 086.22, 086.30), ϥ/ⲣ dots below the zone window, margin numerals, the "(?)" point (089.12). Caught before commit:
  086.2 a ⲙⲛ stroke written against its measurement and 090.4 a dropped ⲁ (both by the print preview; §3.36–37), 090.11 a dot written under
  ⲧ (reconcile). Dotted ϣ accepted after 8× comparison: 088.9, 089.23; none on 086, 087, 090. Kephalaion 32 ends 086.17, 33 ends 086.30,
  34 ends 087.13, 35 ends 087.29, 36 ends 088.33, 37 ends 089.17, none with an end sign; 33 opens 86.18, 34 opens 86.31, 35 opens 87.14,
  36 opens 87.30, 37 opens 89.1, 38 opens 89.18. Method §3 items 36–37; decisions §4 (2026-11-25). No new sign types (one more block, 88.21;
  one more apostrophe, 90.4). No pages skipped.

- **2026-11-26** — Routine run: read 091–095 on `reading/2026-11-26`. All five validate "ok"; all 95 pages re-validated after each vocabulary change
  (`41ab7ed`, `5f50928`, `afbcf57`: new id `app.original-reading`; variants for page-condition, added-above, expunged, sic). Reconcile flags explained:
  dot rows at the zone centre and pale dots of area < 6 (091.10/12/21/33, 092.10/25, 095.5/10–13), dots below the zone window (093.24, 095.18), letter
  feet and bracket feet (095.3/11/16), a dot under a restored letter (094.11). Caught before commit: 092.14 ϣ → ⲥ (print preview), 092.27 ϭⲱⲱ̣ⲛⲧ (8×),
  095.23 a line-end "block" that is a smudged ⲛ (print preview, pixel rows). Dotted ϣ accepted after 8× comparison: 091.4, 092.25, 093.10, 093.24; none
  on 094, 095. Kephalaion 38 (opened 89.18) runs through all five pages; sections open in ekthesis or after "leer" with enlarged letters. Method §3
  items 38–40; decisions §4 (2026-11-26). No new sign types (one more block, 93.30). No pages skipped.

- **2026-11-27** — Routine run: read 096–100 on `reading/2026-11-27`. All five validate "ok"; all 100 pages re-validated after each vocabulary change (`ec6ed70`
  "Es müßte lauten" → `conjecture`; `82f0548` "Über … etwas übergeschrieben" → `added-above`; ids unchanged). Reconcile flags explained: dot rows at the zone
  centre (096.11, 097.11, 098.12/22, 099.33), dots of area < 6 (096.6, 097.10), dots cut by the lower edge of the window (099.18, 100.23), a dotted ϣ's bowl dot
  (099.12), a broken letter foot counted as a dot (099.28), dots under restored or bracket-adjacent letters (097.7/9/15/16/33/34). Caught before commit: 100.31
  a ⲧ read from the orientation sheet that the page does not print (6×; §3.41), 097.4 a stroke first put on the wrong ⲙⲡⲥⲉϫⲉ (pixel rows). Dotted ϣ accepted after
  8× comparison: 096.17, 097.6, 097.10, 097.26, 099.10, 099.12; none on 098, 100. Kephalaion 38 (opened 89.18) runs through all five pages; sections open in ekthesis,
  after "leer" or after unmarked blanks with enlarged letters. Method §3 items 41–43; decisions §4 (2026-11-27). No new sign types (one more block, 98.23; one more
  middle dot, 96.25). No pages skipped.

- **2026-11-28** — Routine run: read 101–105 on `reading/2026-11-28`. All five validate "ok"; all 105 pages re-validated after each vocabulary change (`47e11e0`
  "leer" inside a restoration → `blank-probable`; `60d3310` "kleiner geschrieben, wohl nachgetragen" → `written-small`; `7b147ed` new id `app.ligature`). Reconcile flags
  explained: dot rows at the zone centre (101.34, 103.13, 104.14, 105.34), dots of area < 6 or below the ink threshold (102.34, 103.11/12, 105.29), dots right of a ⲣ
  descender below the window (101.14), a dot joined to ϩ (104.10), a dotted ϣ's bowl dot (101.17), letter and bracket feet (102.30, 103.6, 104.26/28), margin numerals
  and title ornaments (102.14, 104.22, 105.16/17), the colon (102.12, 103.33). Notes of 101–102 completed with the flag explanations in a separate commit (`e6bc94f`, notes
  only). Caught before commit: the reading of the 103.21 footnote written without its stroke (preview; §3.44). Dotted ϣ accepted after 8× comparison: 101.17, 102.16,
  103.24, 104.8; none on 105. Kephalaion 38 ends 102.12 with `:—`; 39 opens 102.13 and ends 104.20 ("leer"); 40 opens 104.21 and ends 105.14 (ⲛ[ⲛⲁ]ⲛⲏϩⲉ + "leer");
  41 opens 105.15. Method §3 items 44–45; decisions §4 (2026-11-28). No new sign types (two more blocks, 101.9, 101.30; one more colon, 103.33; one more apostrophe,
  103.4; one more `:—`, 102.12). No pages skipped.

- **2026-11-30** — Routine run (started 2026-11-28): read 106–110 on `reading/2026-11-28`. All five validate "ok"; all 110 pages re-validated after the vocabulary change
  (`e5dbcb5`: "… ist wahrscheinlich Rest von …" → `conjecture`, id unchanged). Reconcile flags explained: dot rows at the zone centre (106.26, 107.33, 108.17/18/21/33/35,
  109.9/28/36, 110.17/34), dots of area < 6 (109.11, 110.4), a broken ⲉ terminal (106.28), the foot of ⲝ (109.26), the foot of a restored ⲙ (110.18), the foot of an enlarged
  Ⲡ (110.29), the block sign (110.14), a dot under an added-above letter (110.21), a ⲣ dot below the window (110.35). Caught before commit: 108.8 block spacing against 68.4
  (`c1ec683`, §3.46). Dotted ϣ accepted after 8× comparison: 107.2, 107.12, 108.6, 109.26; none on 106, 110. Kephalaion 41 ends 106.20 (ϣⲁ ⲁⲛⲏϩⲉ, no sign); 42 opens 106.21
  and runs to the end of 110. Method §3 item 46; decisions §4 (2026-11-30). No new sign types (two more blocks, 108.8, 110.14). No pages skipped.

- **2026-12-01** — Routine run: read 112–115 and re-read the pilot page 111 with the strict method, on `reading/2026-12-01` (the user pointed out that 111 was
  only a pilot page and must not be skipped, and that the run ends at 115; a started draft of 116 was discarded). All five validate "ok"; all pages re-validated
  after each vocabulary change (`1c3523e` "Ableitung von …?" → `grammar`; `34e8196` "Am Rande noch zu lesen" → `margin-addition`; ids unchanged). Reconcile flags
  explained: dots cut by the lower edge of the window (111.1, 112.34, 113.1), dot rows at the zone centre (112.36, 113.15, 115.30, 111.34), the German g of
  "abgerieben" (112.17, 113.20), a dot of area 5 (115.4). Caught before commit: on 111 seven words drafted with ⲱⲟⲩ for ⲱⲩ, ⲡⲙⲛⲧ for ⲡⲓⲙⲛⲧ and ϣⲱⲛⲧ for ϣⲛⲧ
  (glyph columns, §3.47); after commit: 115.22 ⲉⲣⲱⲟⲩ → ⲉⲣⲱⲩ (`447b642`, its own commit). Dotted ϣ accepted after 8× comparison: 111.28, 112.34; none on 113–115.
  Kephalaion 42 ends 111.17 ("leer"), 43 opens 111.18 and ends 113.25 ("leer"), 44 opens 113.26 and runs to the end of 115; none with an end sign. Method §3
  item 47; decisions §4 (2026-12-01). No new sign types (one more block, 114.5; one more high-point, 112.33; one more apostrophe, 115.11).


- **2026-12-02** — Routine run (finished 2026-12-03 after one worker restart): read 116–120 on `reading/2026-12-02`. All five validate "ok"; all pages re-validated after each
  vocabulary change (`08f78fc` quoted parallel text → `parallel`, "scheint über der Zeile nachgetragen" → `added-above`; `3c5dbe9` "Steht x für y?" → `conjecture`, "x im 1. y / x in y über der
  Zeile" → `added-above`; `416fb65` "vgl." → `parallel`; `5dcacac` new id `ed.blank-query` for "leer?"). Reconcile flags explained: dot rows at the zone centre (116.10/15/21), dots of area < 6 (117.2,
  118.7/16, 119.14, 120.6/17), dots cut by the lower edge of the window (116.12, 117.4, 119.25), letters left of the window's x 470 (119.16/20), German letters (116.17 g, 120.31 "?"), the colon of `:—`
  (120.20), tails of ϣ, ϩ, ⲁ (118.15/17, 119.1/6/7/9/30). Caught before commit: 120.31 ⲛⲕⲟⲥ drafted as ⲛⲕⲟⲥⲙⲟⲥ (the footnote's form, §3.47; found by checking the footnote against the line);
  after commit: 119.31 a middle dot first dismissed as a pale spot (`4083888`, §3.48). A word-against-ink-columns check (§3.47) on all five pages showed only merged ⲧ+letter and ⲙⲙ pairs.
  Dotted ϣ accepted after 8× comparison: 119.15, 120.17; none on 116–118. Kephalaion 44 ends with 115; 45 opens 116.1 and ends 117.9 (no sign); 46 opens 117.10 and ends 118.12 (no "leer", no sign);
  47 opens 118.13 and ends 120.20 with `:—`; 48 opens 120.21. Method §3 item 48; decisions §4 (2026-12-02). No new sign types (one more block 118.23, apostrophe 118.2, middot 119.31, `:—` 120.20).
  No pages skipped.

- **2026-12-03** — Routine run: read 121–125 on `reading/2026-12-03`. All five validate "ok"; all 118 pages re-validated after each vocabulary change (`1091ac6` "plur. von" / "in die beiden Bestandteile … zerlegt" → `grammar`; `15213f4` "Besser" → `conjecture`; `9a9a1fe` new id `app.not-written`). Reconcile flags explained: dots of area < 6 on the pale p. 124 (most lines) and 123.32, dot rows at the line centre (124.16/20), dots cut by the lower edge of the window (123.29/30, 125.19), letter feet (124.19/31, 125.7), pieces of "leer" (121.32, 125.17), the tail of ⲁ (121.11), the foot of ⲗ (121.34). Caught before commit: 121.8/26/27 ⲱϣϥ → ⲱϥ, 124.17 ⲛⲧⲡⲥⲁ → ⲛⲡⲥⲁ, 125.9 ⲡⲡ → ⲡ (word check), 124.32 a missing line of dots (preview), 121 ll. 1, 5, 11, 15 stroke decisions first read off pixel maps by eye (recomputed); after commit: 121.2 ⲛⲟⲩⲡⲧⲱⲙⲁ and 121.21 ⲉⲧϣⲗⲏ (`e47794c`, its own commit; §3.49). Dotted ϣ accepted after 8× comparison: 123.22 (two); none on 121, 122, 124, 125. Kephalaion 48 runs to the foot of 124 (a line of dots; whether it had an end sign cannot be seen); 49 opens 125.1 and ends 125.24 ("leer", no sign); 50 opens 125.25. Method §3 item 49; decisions §4 (2026-12-03). No new sign types (one more block 121.31, one more middot 125.9). No pages skipped.

- **2026-12-04** — Routine run: read 126–130 on `reading/2026-12-04`. All five validate "ok"; all pages re-validated after each vocabulary change (`10f0ea7` "oberhalb von … wahrscheinlich …" → `added-above`; `1cebda2` "Das zweite … in … über der Zeile" → `added-above`; ids unchanged). Reconcile flags explained: detached tails and feet of ⲁ, ϩ, ⲙ, ⲱ at the baseline (126), dots of area < 6 (126, 128.8/10, 129.14, most bracket runs on 130), ⲣ dots cut by the lower edge of the window (127.3, 129.2, 130.7/21/25), a dotted letter inside a restoration (129.12), the lower dot of `:—` (129.4), feet of enlarged Ⲕ and of ⲭ (130.14/23), the "abgerieben" lines (128.28–31). Caught before commit: 129.18 a run of 4 that is 3 (reconcile), 127 four bars over ⲃ first taken for the letter's top (pixel maps, §3.50). Dotted ϣ accepted after 8× comparison: 129.8, 130.5; none on 126–128. Kephalaion 50 ends 126.29 ("leer"), 51 opens 126.30 and ends 127.23 ("leer"), 52 opens 127.24 and ends 129.4 with `:—`, 53 opens 129.5 and runs to the end of 130. Method §3 item 50; decisions §4 (2026-12-04). New sign occurrences: point 129.29 (the second), apostrophe 127.17, `:—` 129.4. No tool changes. No pages skipped.
- **2026-12-07** — Routine run: read 131–135 on `reading/2026-12-07`. All five validate "ok"; all pages re-validated after the vocabulary change (`a896365`:
  "zu streichen" → `correction`, id unchanged). A sign type `dash` was added for 133.5 and reverted the same hour when the marks proved to be the margin numerals'
  strokes (§3.51); both commits were dropped from the branch before any page was committed, so no tool change remains. Reconcile flags explained: dot rows at the
  zone centre (131.1, 132.1, 132.24, 133.26, 133.31), ⲣ dots cut by the lower edge of the window (131.15/16/27, 133.29, 135.6), a ϩ dot below the window (133.9),
  broken ends of ϩ (132.7, 132.12), tails of ⲁ (131.28, 132.28), a bowl dot of ϣ (132.1), a dot joined to ⲓ (135.18); 134 has no flags. The word check (§3.47)
  flagged only ϥ and ⲫ split into two ink columns (133.18/19/30). Dotted ϣ accepted after 8× comparison: 131.12, 132.1, 135.26; none on 133, 134.
  Kephalaion 53 ends 131.9 ("leer"), 54 opens 131.10 and ends 133.3 (ⲁⲡⲛⲟⲩⲛ̣, no "leer", no sign), 55 opens 133.4 and runs to the end of 135. Method §3 item 51;
  decisions §4 (2026-12-07). No new sign types (one more block, 132.15). No pages skipped.
- **2026-12-08** — Routine run: read 136–140 on `reading/2026-12-08`. All five validate "ok"; all 133 pages re-validated after the vocabulary change (`71c7001`: "Zu …
  vgl. Till, Achmim. Gram." → `grammar`, id unchanged). Reconcile flags explained: a detached tail of ⲁ (136.1), pieces of "leer" (136.20, 137.22), a dot of area 4
  (138.2), dot rows at the zone centre (137.16, 137.32, 139.30, 139.31), a dotted letter inside a restoration (137.31), the braced "unlesbar" lines (140.30, 32).
  Caught before commit: 138.18 ⲙ̄ⲡⲛⲁⲃⲉ and 138.28 ⲙ̄ⲡⲉⲧⲁⲩϫⲓⲧϥ drafted with two ⲡ (§3.52), 139.9 a run of five first counted as four at the strip join (§3.23),
  139.31 a dot row of 29 first drafted 30 (counted from the positions, §3.26). Dotted ϣ accepted after 8× comparison: 138.29, 139.24; none on 136, 137, 140.
  Kephalaion 55 ends 137.11 (ⲡⲕⲟⲥⲙⲟⲥ, no "leer", no sign); 56 opens 137.12 and runs to the end of 140. Method §3 item 52; decisions §4 (2026-12-08). No new sign
  types and no new sign occurrences. No pages skipped.
- **2026-12-09** — Five-page pilot (single agent, worktree `parallel-2026-12-09/b01`, base `229c94c0`): read 141–145, **uncommitted**. All five validate "ok" with
  their drafts; all 138 TEI pages re-validated after the vocabulary change ("Polotsky …" → `conjecture`, id unchanged). Reconcile flags explained: 141.15 a pale
  dot of area 3 accepted (§3.48), 141.30/31 dot runs on the zone centre, 142.7 the end of the tail of ϩ, 144.19 the foot of the German "leer"; 143 and 145 have
  none. Spaces flags explained in the page notes (dot-pitch runs, enlarged initials, the 143.32 turnover, the 144.22 blank). Dotted ϣ accepted after 8×
  comparison: 141.30, 143.32; none on 142, 144, 145. Kephalaion 56 ends 144.12 ("leer", no sign); 57 opens 144.13 and runs on past 145. Method §3 item 53;
  decisions §4 (2026-12-09). Sign occurrences: middot 144.8, high point 144.28, block 143.29. No pages skipped.
- **2026-12-10** — Run 146–150 (single agent, worktree `parallel-2026-12-09/b01`, continuing the pilot; stopped once mid-147 by the coordinator and resumed at
  147.10, nothing lost): read 146–150, **uncommitted**. All five validate "ok" with their drafts; all 143 TEI pages re-validated after the vocabulary change (new id
  `added-at-line-edge`, 148.3/4). Reconcile flags explained: ball terminals of margin numerals (146.3, 147.3/9/29, 148.19/23, 149.20/25/29), a dot joined to ϩ by
  a neck (147.31), a ⲣ dot right of the descender inside the letter's box (148.28), lacuna dots one row above the window (149.10, 150.13). Spaces flags explained in
  the page notes (the gap after the margin numeral, "leer", enlarged initials, title lines, dot-pitch runs). Caught before the page was finished: 150.15
  ⲥⲉⲛⲁⲕⲁⲣⲱⲩ first drafted ⲕⲁⲣⲱⲟⲩ (preview, §3.54). User check: the point before ⲛ̄ⲛϭⲁⲙ at 146.1 is a genuine printed dot (no change). No dotted ϣ on 146–150.
  Kephalaion 57 ends 147.20 (no "leer", no sign); 58 opens 147.21 and ends 148.20 (no "leer", no sign); 59 opens 148.21 and runs on past 150. Method §3 item 54;
  decisions §4 (2026-12-10). Sign occurrences: middle dots 146.1/4/5/18/20/22, colon 146.16. No tool or skill changes. No pages skipped.
- **2026-12-10** — Integrated the six parallel reading worktrees: pp. 141–158 and 160–176 (35 page XML/review-image pairs; p. 159 was not re-read). The page pairs
  were committed one page per commit; hatching encode/decode support was committed separately (`cb7c11f1`). Merged additive vocabulary variants/new ids. All 168
  TEI pages in the integration worktree validate "ok"; decompiling pp. 157–158 and validating their drafts preserves all five hatching glyphs. Adjacent chapter
  checks resolve 161.31 → 65 continues and 66 opens at 164.9. The p. 171.12 bare-form footnote remains an explicit editorial uncertainty (§2, §4). Sign addenda and
  page rows are recorded above. No skill or environment changes.
- **2026-12-10 (p. 165 follow-up)** — User review flagged `vac.` at l. 26: the printed line number is empty, but the edition does not print "leer." Removed the
  `vac.` encoding while retaining line 26; updated `model.lines_of` to preserve an explicitly empty numbered line. Regenerated the p. 165 review image and revalidated
  all 168 TEI pages. The three smaller-script lines below the footnotes remain transcribed as bottom apparatus and continue l. 24.
- **2026-12-10 (repository restructure, branch `cleanup/separate-concerns`)** — No page was read or changed in content. (1) The page scans moved from
  `output/projects/kephalaia_v2/coptic/images/` to `data/kephalaia/scans/` (283 files, git-ignored; they can be restored from Drive or re-rendered from the source PDFs with the two extractors in `archive/kephalaia_v2/scripts/`, which reproduce the current files pixel for pixel); `model.IMAGES`, the skill's file table, `.gitignore`
  and the `<graphic url>` of all 168 TEI pages were updated — nothing else in the TEI changed, and all 168 pages validate "ok". **The only change for the scheduled
  task is step 2: the image is `data/kephalaia/scans/keph_pNNN.jpg`; every other path is unchanged.** (2) The v2 pipeline and everything derived from its Coptic
  moved to `archive/kephalaia_v2/` (marked unusable as a Coptic source); the OCR pipelines, the Manual Reviewer site and their skills were removed (recoverable from the tag
  `pre-restructure-2026-12-10`). (3) Found while moving the scans: pp. 245–291 and `keph_p244_cont` are 1700×2200 (second volume) and the reading tools assume 1553×2258 — recorded in §2,
  not changed. (4) Documentation: the long README text moved to `docs/kephalaia_v1_pipeline.md` and was corrected, the new `README.md` and `data/kephalaia/README.md` describe the
  separated sub-projects, and the research notes moved to `docs/research/`. The v1.0 and v1.1 PDFs reproduce from the tracked inputs (see `docs/reproducing_editions.md`). No skill, vocabulary or reading-tool changes.
- **2026-12-10** — Routine run: read 177–181 on `reading/2026-12-10`. All five validate "ok"; all 173 pages re-validated after each tool and vocabulary change
  (`880e7ce` "Lücke" → `papyrus-hole`; `27713e1` new sign type `comma`; `f3d6e1c` "scheint Dittographie" → `dittography`, "Desgl." → `correction`). Reconcile flags
  explained: margin numerals at 470–508 (all pages), the dot under a surplus letter (177.6), ϥ/ϩ/ⲣ dots cut by the lower edge of the window (177.24/25, 178.20),
  a dot joined by a neck (178.1), a detached ⲥ terminal (178.10), a dot falling apart into pieces (180.33), a dotted letter in a restoration (181.14), a dot right
  of the window (181.25). Caught before commit: 179.31 missing from the draft (preview, §3.55); 180.20–24 join bars first written on ϥ only (recomputed: both);
  180 page number first given strokes (frame). Dotted ϣ accepted after 8× comparison: 181.14, 181.20; none on 177–180. Kephalaion 72 ends 178.23 ("leer", no
  sign), 73 opens 178.24 and ends 180.26 ("leer", no sign), 74 opens 180.27 and ends 181.31 (no "leer", no sign), 75 opens 181.31/32. Method §3 item 55;
  decisions §4 (2026-12-10, pp. 177–181). New sign type comma (180.31); one more apostrophe (179.1). No pages skipped. After PR #30 (repository restructure) landed on main, main was merged into the branch: the ledger conflict kept both §6 entries, and the `<graphic url>` of 177–181 was moved to `data/kephalaia/scans/` like the other pages (no other TEI change; all 173 pages validate "ok").
- **2026-12-10/11** — Audit of the "needs audit" pages 010–017 and the pilot pages 049, 159, 183 on `claude/upbeat-dirac-rnqkpq` (user request), one
  commit per page: 015 `9c8a44e`, 016 `dcf95ea`, 017 `b5e7f0a` + `0579021`, 010 `d742b4d`, 011 `3a7a9e7`, 012 `3144058`, 013 `4a6f26d`, 014 `f45a78d`,
  049 `dc77240`, 159 `d112a36`, 183 `16007c9`. Method: every line at 4× with the current reading printed under the strips, strokes measured on the
  densest bar row, dot runs from `measure.py dots`, every sublinear dot on a contact sheet (new, §3.56), ϣ/ⲯ at 5–8×, footnotes at 5×. 32 corrections:
  22 strokes (mostly ϩⲛ/ϩⲙ group strokes with ϩ under 50 %, four the other way to both), 3 invented letters (13.7, 14.25, 15.34), 3 misplaced or
  missed sublinear dots (11.20, 11.25, 17.16), 1 dot added under an enlarged initial (159.28), 1 apostrophe (17.13), 2 footnote conjectures (10.5,
  14.12). 012 and 049 needed no correction. All 11 pages validate "ok". No tool, skill or vocabulary change; the contact-sheet and audit-sheet helpers
  stayed in the session scratchpad (the dot sheet was added afterwards as `dotsheet.py`, see the next entry). Scans were downloaded from the Drive folder `scans` (id `1gR4tbVKzi5yCtx1FY6ZSSbSa3ooF1mht`).
- **2026-12-11** — Tool change (user request): `dotsheet.py` added to `scripts/projects/kephalaia_reading/` and to the skill as workflow step 7b. It
  is the contact sheet of §3.56, reading line positions from the layer zones instead of the draft; on 011, 017 and 183 its output is identical to the
  scratch version used in the audit. No page changed; all 173 pages validate "ok".
- **2026-12-15** — Fusion trial, single reader, 182, 184, 185 (99 lines); 183 already audited, none skipped. A viewer limit
  interrupted the first pass on 182. After the local commit, reread the scan at 4×, checked special letters at 8× and
  the footnote at 5×; the fresh draft matched the header and all 34 lines. Confirmed the addition on 182.21. Corrected
  dotted ⲧ to dotted ⲡ at 185.17 (two legs, dot x866) before committing. Vocabulary `d234ac71`: added `destroyed-illegible`
  and a wording of `illegible` (§4). No skill or tracked tool change. Windows interpreter split in §5. All three draft
  round trips and all 176 XML pages validate; checked dot sheets, joins, aligned previews and review images. Remaining
  reconciliation flags (positions in original scan pixels; no count padding):
  - 182.7 x717/y558 is the lower curve of ⲥ, not a separate dot; 182.8 x635/y600 as in §4, seven gap dots x1043–1202.
  - 184.6 x470/y549 clipped enlarged ⲉ; 16 x572/y957 area 3, fourth of seven. On 21 the nine x886,912,939,965,992,1019,
    1046,1072,1099 and two x1220,1247 are at y1168–70, above the counting band. On 22 the rho dot (§4) is missed by both
    checks, shifting the dot sheet; nine of fifteen at x853,880,907,933,960,986,1013,1065,1092 start at y1209–10.
    On 28 x494,520,1032,1059,1086,1173,1235,1261 (y1457–58) and 30 x903,930,957,975,1002,1028,1055,1081,1107,1134,1161
    (y1539–40) are likewise at mid-height.
  - 185.4 x1229/y451 and 6 x1149,1176/y535 are above the band. Left edge x470 clips brackets on 9 (y668) and 25 (y1327)
    and misses the first dot x467 on 19,20,21,27,29,30,31 (y1070,1111,1152,1400,1482,1523,1564). On 21 x680/y1153
    has area 4. On 25 two x552,579 and twenty-three x660–1243 lie at y1317–18; only the letter dots x609,629 and the
    clipped bracket are counted. On 32 x470,507,538,571,631,773 are parts of German print, not dot runs; one whole-line
    statement. Dot-sheet omissions or shifts on 4,10,15,16,25 checked against the points on the scan at x851/872,
    1217/1243, 584/602/1036, 612/632/649/663 and 609/629 respectively.
- **2026-12-15** — Continued on `reading/2026-12-15-2` after #34. Page 186 validated and compared, none skipped.
  Reconcile: 19 misses the third dot x951/y1066 (area 1 below 130; §4); 21 counts the clipped numeral 2 at x470/y1146
  beside five real points at x515,533,546,561,580. Dot-sheet exceptions verified at 10×: 6 x512,523,1027 and
  26 x1127,1140,1160. The only `leer` is on 24. No skill, tool or vocabulary change.
- **2026-12-15** — Read and compared 187; none skipped. Added "x zu lesen" to `app.correction` (`d57fab78`); all
  178 pages validate. No tool or skill change. Reconcile misses the enlarged alpha's dot x517/y733 on 11 (below
  the window); x470/y1169,1461,1585 are clipped margin numerals on 22,29,32. On 25 x553/y1300 and x572/y1304 are
  inside the restoration, so counted as restored, unlike x596/y1300 outside. Dot sheet misses the omega point
  x598/y887 on 15, distinct from the two bracketed dots at x547,573 (10×). On 27 the bar x904–962 covers ⲛⲭⲥ
  but only one pixel of ⲙ. The blank on 26 is printed `leer`.
  **Verification order:** the viewer returned a limit message instead of the last two strips and the check images.
  I pushed 187 prematurely and reported the recheck before all the images were visible. The first draft comparison
  was not a visual check. After the strips actually displayed I read 28–32 at 4× into a fresh draft (exact match),
  checked the footnotes, enlarged letters, lower zones, dots, joins, aligned print and final JPEG, and repeated
  validation and reconciliation. No XML or image change. A limit message is not an inspection: stop at that line
  until the scan is visible, before drafting or committing.
- **2026-12-15** — Read and compared 188; none skipped. Rechecked the scan strips after the viewer limit, both
  footnotes and the chapter transition. All 179 pages validate. Reconcile: on 2, 12 and 22 the clipped final
  digit 2 contributes x470/y366,791,1207. On 11 all 27 dots x557–1247 start at y751–753, above the detector's
  lower zone. On 19 the enlarged tau's point x529/y1101 falls below the window (six pixels below grey 150,
  darkest 112); five more at x560,575,590,697,708. The dot sheet also misses the inner points of ϣ on 3 and
  22 (x1226,1306). On 21 the bar x831–850 spans 10/20 of ⲙ and 8/15 of ⲛ: both. The bars on 26 and 28 cover
  only the first of two touching ⲙ. Printed `leer` on 6, 29 and 33. No skill, tool or vocabulary change.
- **2026-12-15** — Read and compared 189; none skipped. Vocabulary `aed1caed`: second-letter wording and
  footnote-only repetition (§4); no tool or skill change. All 180 pages validate. The 57 body points and the
  running-title mu point x874/y277 are separate. Reconcile clips low rho points on 4 x534/y460 and 19
  x1160/y1082 (5 and 4 pixels in the window, 8 and 10 in full). Margin digits add x470/y776,1199,1447
  on 12,22,28; the actual points are x591,933,891. Gap pitch accounts for the extra spaces on 20 (5 + 4
  illegible) and 31 (7 lost + 4 illegible). Bars x1153–1205 and x1190–1247 on 17 and 20 cover ⲥⲏ[ⲣ],
  not the preceding pi. On 22 x935–953 covers 7/15 and 9/15: only the second nu is barred.
- **2026-12-15** — The first report of a complete recheck of 189 was premature: matching drafts did not
  establish that the enlargements had displayed. After `a208fed7`, compared the running title and all 31
  lines with visible overlapping 4× strips, the numeral and notes at 6×, the aligned print and review.
  Confirmed the break at 16–17 and the low rho points on 4 and 19. No change to the page.
- **2026-12-15** — Read 190; none skipped. The two flanking numerals at y806 belong to 12.
  On 17 the queried restoration precedes the word corrected by adding ⟨ⲙⲉ⟩. Printed `leer` on 16, 18, 21.
  Inner points of ϣ x610,687,588 on 5,15,23. On 26 the bar x580–599 covers 11/21 of ⲙ and 8/15 of ⲛ.
  Reconcile counts the point sign x1288/y698 on 10 alongside four lost dots and two letter points; clipped
  numerals x470/y786,1199 on 12,22. On 23 four illegible dots x1038,1065,1092,1118 start at y1239 above
  the cutoff. On 30 x573 and seven lost dots x1001,1027,1053,1079,1106,1132,1159 start at y1527; only
  the last lost dot x1185/y1528 and nu point x978/y1533 register. No tool, skill or vocabulary change.
  The image limit interrupted the final checks before commit. After `a208fed7`, a fresh reading of 28–31
  at 4× matched all four rows exactly. Checked the notes, special letters, 38 point tiles, joins, aligned
  print and review image. Both 189 and 190 passed draft validation; neither XML nor comparison changed.
- **2026-12-15** — Read and compared 191; none skipped. Added `app.text-defective` (`32af194f`); all 181
  earlier pages validated. No tool or skill change. On 2 the bar covers 47% of nu and 58% of fai; on 20
  43% of hori and 60% of nu. Only the second letter in each pair takes the stroke. The two points x569,595
  on 25 precede sigma at gap pitch. Printed blanks on 8, 13, 15, 19, 24, 26 and 30. Reconcile includes
  the lower point of the colon x1057/y614 on 8 and the foot of the margin numeral x470/y1567 on 31,
  outside the sixteen bracketed dots x579–976. The speck over the dash on 8 has only two pixels below
  grey 150. All 16 sublinear points matched their letters.
- **2026-12-15** — Read and compared 192; none skipped. As on 181.31, the last words of 79 and
  numeral of 80 share l. 3. The title starts 80 on 4; its two numerals stand at y459. Printed blanks
  on 3, 11, 13 and 15; ordinary 37 px spaces before both large mid-line taus (25, 30). On 2 mu takes
  the bar at 50%, nu does not at 47%; on 9 nu and fai share it at 50% and 54%. Reconcile counts the
  margin digits at x472/y399 on 3 and x470/y1184 on 22. The actual points are under nu x623 on 3,
  under fai x932 and two illegible dots x1275,1301 on 22. The extra dot-sheet candidate x1256/y1120
  is beyond the last epsilon of 20 and 14 px below its foot, grey 133: interlinear blemish (§3.43).
  Checked all 23 text points and the separate header point x846/y273. No skill, tool or vocabulary change.
- **2026-12-15** — Read and compared 193; none skipped. Quire signature (§4): vocabulary `919b460b`,
  optional row in the compiler, model, decompiler, validation, layers and both renders `5cf7bc55`,
  reading skill `7d714d39`. All 184 pages validate. Checked the signature round trip including its
  point, value and centre, and rejection of an absent, misreferenced or undotted signature against
  the draft. No earlier page changed. On 3 keep the proposed reading in the apparatus. Dotted psi on
  7; two four-dot losses around iota on 16; five bare dots and twelve lost on 18. Close the unclosed
  restoration on 20 at line end as on 190.8. Printed blanks on 11, 14, 22 only. Chapter 81 on 23;
  title numerals at y1275. Checked 23 text points, eight on the title and the separate kappa and
  theta points above. The only reconcile difference is the foot of the line number 2 at x470/y347;
  mu x1084/y355, one bare dot x1118 and six bracketed x1154–1286 are distinct.
- **2026-12-15** — Read and compared 194, continuing chapter 81; none skipped. All 185 pages validate.
  No tool, vocabulary or skill change. On 4 the return of ϩ at y433 is below the x-height (y419–432):
  bar x1079–1099 covers 46/64%, ⲛ alone. On 12 and 16 exactly half of ⲙ is covered, on 19 only 48%.
  Second closing bracket on 13 as on 68.6. Dotted ϣ on 13 and 19. Counted 25 lost and 150 illegible
  positions in 44 runs. On 19 x912 and 1010 are outside the brackets, x948 and 974 inside. Only 31
  has a printed blank. Reconcile: five points in the restoration on 12 (x678,694,727,742,755);
  margin digits on 13 (476/797), 15 (475/880), 20,21,24,26,28,29 (x470 at y1087,1128,1252,1334,1416,1457;
  also 478/1456 on 29). On 23 x734,761,787 at y1210 are too high. On 25 the eight and three dots
  and six of the final ten start at y1292–1293 (x584,610,637,663,690,716,742,768; 956,982,1009;
  1149,1176,1203,1256,1361,1388); the four at y1294 count. Low ⲧ point on 32 (§3.58).
- **2026-12-15** — Read and compared 195 (81); none skipped. All 186 readings validate. The compiler
  now declares categories used only in the apparatus (d8a2e703); the layers and review retain their
  descriptions with the relevant quotation (6f099d67). Tested the bottom fragment through decompilation,
  recompilation and review. No earlier page, vocabulary or skill changed. Of 20 runs, 43 positions are
  lost and 41 illegible. All 26 letter points paired. Blurred ⲛ on 9: uprights and diagonal remnants
  x659–673 (§3.39). High bars span ⲛⲕ on 14 and ⲣϥ on 27. Final dot on 23 at the ordinary gap pitch.
  Reconcile: on 1 all sixteen dots start high (y308 at x892,918,945,971,998,1025; y307 at x1051,1078,
  1105,1131,1157,1184,1210,1237,1264,1290). Numeral fragments on 3,5,9,13,19,23,29 respectively
  at 484/388, 484/470, 486/635, 486/800, 487/1046, 489/1210, 489/1456. On 31 x614/y1540 is five
  pixels; the separate point x904/y1548 belongs to ⲭ. Also checked the cancelling pair on 15 (§3.59).
- **2026-12-15** — Read and compared 196 (81); none skipped. All 187 pages validate. No change to
  the tools, skill or vocabulary. Counted 53 lost and 48 illegible places; three further losses of
  unknown extent. On 19 the runs split 3/1 and 4/1, on 20 4/2 and 6/10 at the brackets. Shared bars
  on 2, 15, 30 and 34; only the right letter on 7, 20 and 22. The faint tick on 22 is least certain.
  Printed vacancies on 10, 17, 22, 24 and 31. All 28 sublinear points paired; the extra tile on 33
  belongs to 34 (§3.60). Reconcile counts parts of margin digits on 9, 13 and 19 at x485/y658,
  x484/y822 and x484/y1069 respectively. The single continued milestone and empty rows survive
  recompilation; the open-bracket shorthand on 23 recompiles to identical XML.
- **2026-12-15** — Read and compared 197 (81 → 82), none skipped; all 188 pages validate. Tools
  `7727b536` and skill `e9575817` preserve two adjacent shared bars (§3.61); a deliberate merger
  fails draft validation. Earlier 6,228 rows have no such boundary. Vocabulary `65d6a4da` adds
  wording variants on 18 and 34, no new IDs. Counted 57 lost and 138 illegible places, plus the
  abrasion. Printed vacancies only on 16 and 24. All 40 points paired, including three in the title,
  both ϣ bowl points and ⲩ on 34 (these last three above the contact cutoffs). Reconcile on 2
  counts the clipped margin ⲡ at x1161/y395. On 34 the ten dots at x565,592,618,644,671 / 689,715
  / 847,874,901 start at y1695–96, above the y1698 cutoff. It counts the real ⲩ point x814/y1702
  and type fragments x1046/y1698 and x1143/y1702. Closest calls: the terminal gap on 7 and the
  lower bar on 15. Recompilation from the inverse gives identical XML.
- **2026-12-15** — Read and compared 198 (82), none skipped. Vocabulary `d23877f9` distinguishes
  the unquoted addition below the page. No tool or skill change. All 189 readings validate;
  the inverse shorthand on 14 and 18 recompiles identically. Counted 57 lost and 80 illegible
  places plus two uncounted losses. Paired all 38 letter points, including the two ϣ bowl points
  missed by the contact sheet (x731 on 11 and x522 on 19). On 11 and 24 the bar covers 43% of ϩ
  and 60% of ⲛ at x-height, not the low return of ϩ. The first ⲛϥ bar on 16 covers 50%/54%,
  the last 47%/54%. Reconcile misses only high gap dots: on 5 x1157,1185,1211,1237 at y504
  (cutoff 506); on 13 x1127 at y839 (840); on 20 x490,517,543,570 / 864,891,917,943 at
  y1128–29 (1130). The isolated final dot on 13 is the least certain: ordinary gap pitch after ⲓ.
- **2026-12-15** — Read and compared 199 (82), none skipped. No tool, skill or vocabulary change.
  All 190 pages validate; the inverse recompiles identically. Counted 152 lost and 50 illegible
  places plus two uncounted losses, 47 sublinear points and 53 strokes. All eight ϣ undotted;
  straight ϯ on 7, curved ⲯ on 27. Of eleven ⲃ only the one on 10 has a bar (x830–842 y706–707,
  letter top y709). Shared bars on 15, 22 and 31 measure 52/60%, 56/62% and 57/60%.
  Reconcile 13 (8/7): fifth dot at x591/y848 visible at 9×, three pixels below grey 130,
  seven below 150. On 20 the speck before the two lost dots is grey 194 at darkest.
  The attribution on 16 and the isolated dot before the last pair on 21 (x1175, read as
  one illegible place) remain the closest calls.
- **2026-12-15** — Read and compared 200 (82 → 83), none skipped. Added the inline query
  formula to `app.uncertain` (`64ac656a`); no tool or skill change. All 191 readings validate,
  and both queries survive inverse recompilation and appear separately in the comparison.
  Counted 39 lost and 34 illegible places, one uncounted abrasion, 32 letter points and
  39 strokes. Only 8 has `leer`; on 19 the 220 px step after the abrasion is `%` (199.12).
  On 11 the bar covers 6/14 of ϩ at body height and 15/21 of ⲙ, so only ⲙ; on 29 it
  covers 7/14 and 14/20, so both. The title point at x886 is under the next ⲙ.
  All fourteen ϣ undotted, ten ⲃ unbarred, straight ϯ on 7 and 28, curved ⲯ on 12.
  On 32 one lost dot, one bare dot and four lost dots before the restored words.
  Reconcile 33 (5/3): ⲃ and ⲓ points touch via single pixels x540/y1680 and x936/y1685
  (grey 125 and 107); the other three under ⲡ, ⲉ and ⲕ start at x919,944,959.
  The closest call is the blurred final ⲉ on 15: the left stem and three arms persist at 10×.
- **2026-12-15** — Read and compared 201 (83), none skipped. Quoted upper-margin lines:
  vocabulary `00166aca`, validation and review label `ee20455c`, skill `bf93bbed`.
  Checked location/type against drafts, wrong-location cases, separate display and exact
  inverse compilation. All 192 readings validate. The 31 numbered lines have 174 lost
  and 67 illegible places, 37 letter points and 35 strokes. Sixteen ⲃ unbarred; four ϣ
  and the quoted ϣ undotted. On 7 the shared bar reaches exactly half of ⲙ; on 15–16 only
  ⲛ qualifies. On 29 the high stroke spans the three restored letters, not the preceding ⲡ.
  Checked the four-letter ⲛⲟⲩⲉ on 30 at 8×: no ⲧ. Reconcile 2 (15/14) and 19 (23/22):
  faint lost dots x759/y365 and x644/y1065, areas 5 and 4, the closest calls. On 7 (8/2)
  the six bare dots x532,558 and x614,641,667,693 around ⲉ start at y570–571, above
  cutoff y573. On 3 the contact sheet misses the ⲏ point (x602, centre y413, cutoff
  y415) and shifts ϥ into its tile; both points confirmed separately at 10×.
- **2026-12-15** — Read and compared 202 (83), none skipped. No skill, tool or vocabulary
  change. All 193 readings validate. 274 lost and 96 illegible places in 61 runs; 40
  letter points, 46 strokes. Six body ⲃ unbarred, 15 undotted ϣ and nine ϯ. On 4 the bar
  reaches exactly half of ⲛ; on 29 only ⲛ qualifies. On 31 the high bar x807–835 spans
  ⲛⲥ, the lower x839–850 marks ⲣ. Recounted the final run on one enlargement: seven,
  not eight (x1090,1117,1145,1170,1197,1223,1250). Reconcile: 3 (16/15) and 13 (4/3)
  faint dots x964/y399 and x1171/y810, areas 4 and 5. On 15 (27/0) all dots start y892
  before cutoff 893; on 16 (15/1) fourteen start y933–934 before cutoff 936, only the ⲉ
  point counts. On 22 (21/22) margin digit x470/y1179; 27 (12/13) x1267/y1389 is a
  stain (minimum grey 124) beside the fifth lost dot x1273/y1387, not another place.
  On 30 (16/15) a round point joins ⲓ at x676/y1517–1518, the closest call with the
  single baseline dot on 9. On 33 (0/1) x700/y1635 is part of the editorial a. Independently
  checked the four points on 12 and seven on 27 at 9×: contact cutoffs y778 and y1396
  miss all except the ϩ point on 12 (§3.58).
- **2026-12-15** — Read and compared 203 (83), none skipped. All 194 readings validate;
  no skill, tool or vocabulary change. Counted 62 lost and 36 illegible places in 21 runs,
  36 letter points and 61 strokes. Of 29 ϣ only the first on 10 has a separate bowl point
  (x511). Twelve ϯ; all twelve body ⲃ and four in the notes unbarred. On 14, 24 and 30
  the enlarged initial follows "leer"; on 16 it follows a 54 px unmarked blank (x996–1050).
  Reconcile: 2 (3/4) clips the foot of the margin digit at x470/y373; three genuine losses
  x1236,1263,1289. On 24 the contact sheet misses ⲛ (centre y1288.5, cutoff 1289) and
  shifts ⲁ; verified ϩ, ⲛ and ⲁ at x511,529,1158. The scope of the reference on 28 remains
  uncertain; recorded at line level (§4).
- **2026-12-15** — Read p. 204 (kephalaia 83 → 84), none skipped. 33 lines, 1,037 letters,
  26 unclear, 59 restored, 9 gaps and 74 strokes. Footnotes 6 (added-later ϩ), 7 (added-above
  ⲥ), 9 (parallel) and 15 (added-later ϩ) confirmed from the page; the l. 6 text retains its
  oblique ϩ, while the footnote lemma is plain ϩ. Dot sheet misses l. 20's dot under ⲡ at
  x901/y1118 (area 8, cutoff 9); an 8× zoom confirms it between ⲛ at x603 and ⲟ at x918 (§3.63).
  Reconcile flags: l. 22 x470 (line number); l. 23 x470/478 (line number); l. 24 and 26 x470
  (line numbers); l. 25 x470/477 (line number) and x608/644, 1237/1272 (marginal kephalaion
  numerals); l. 27 x470 (line number). Space-check excesses are the line-number/title layout,
  bracketed restorations (5, 10), dot-run intervals (20, 22–23, 32–33), marginal numerals
  (25–26) and the large ekthesis initial (27). All 195 TEI pages validate. No skill, tool or
  vocabulary change.
- **2026-12-24** — Routine run: read 205–209 on `reading/2026-12-24` (kephalaion 84 → 85, 163 lines), none skipped. All five validate "ok"; all 200 TEI
  pages re-validated after the vocabulary change (`3db5bf2`: "ein x ausradiert" → `app.erasure`, id unchanged). No skill or tool change. Reconcile: no flag on
  205–208; 209.31 (2/1) is the ϩ dot joined to its tail inside the letter box. Space-check differences are dot runs, "leer", brackets, margin numerals and
  enlarged-letter legs. Dotted ϣ after the 8× sheets: 206.25, 207.1; none on 205, 208, 209. Kephalaion 84 ends 208.10 ("leer", no end sign); 85 opens 208.11.
  One more block (208.25); its note corrected after commit (`3e0680c`, note only). Decisions §4 (2026-12-24). Residual risks: single-letter obliques read from small ticks (205.2, 207.6, 209.28), the half-tone ϫ
  (208.13), the hairline under 208.18, and which ⲓ of 205.13 the footnote means.
- **2026-12-24** — Second routine run: read 210–214 on `reading/2026-12-24` (kephalaion 85 → 86, 160 lines), none skipped. All five validate "ok". Tool change:
  new sign type `dash` (`3fa2d37`: `model.py`, `decompile.py`, skill table); all 205 TEI pages re-validated "ok" afterwards. No vocabulary change. Kephalaion 85
  ends at 213.20 with `:—`; 86 opens 213.21 (four-line title). Dotted ϣ: 210.23, 214.3 (the latter found from a reconcile flag, §3.64); none on 211–213.
  Reconcile flags explained by margin-numeral feet, letter feet, dots at line-centre height or above/below the window, and joined dots (line notes). Word check:
  214.11 ⲛⲛⲃⲁⲗ corrected to ⲛⲃⲁⲗ before commit; the remaining flags are merged glyph columns (ⲙⲙ, ⲧⲧ, ⲙⲛ). Decisions §4 (2026-12-24, second run).
  Residual risks: the interline bars 210.31, 211.13, 212.7 (which line they belong to), the pale tick 214.5, the pale middot 211.2, the dash 213.27 as a sign
  rather than a blemish, and the content attribution of the block-numbered footnote of 212.
- **2026-12-24** — Third routine run: read 215–219 on `reading/2026-12-24` (kephalaion 86 → 87 → 88, 163 lines), none skipped. All five validate "ok".
  Tool changes: quire signatures at the upper right and without a frame (`64a6cfa`, corrected for 217 in `dd58af7`), optional running title (`1199904`);
  vocabulary ids `quire-end` and `header-missing`, variants for `quire-start` and `papyrus-hole`; all 210 TEI pages re-validated "ok" after each change.
  Kephalaion 86 ends at 216.30 and 87 at 218.32 with :—; 87 opens 216.31, 88 at 219.1. Dotted ϣ: 215.7, 215.10, 215.15 (all at a line start); none on 216–219.
  Reconcile flags explained by margin-numeral feet, dots at line-centre height, a ϩ dot joined to its tail (216.4) and the colon of :— (line notes).
  Caught before commit: 218.2 ⲙⲡⲃ̄ⲣⲉ (drafted with ⲣⲣ, §3.54), 219.34 (missing line, §3.65), 217.4 a speck first taken for a middot, 219 header (first drafted
  without the tool support). Decisions §4 (2026-12-24, third run). Residual risks: the 219.24 broken ⲛ, the pale middot 217.32, the placement of ⟨ⲉⲛ⟩ in 216.17,
  join bars at exactly 50 % (215.6/7/19, 217.13, 219.15), and whether 216's bare ⲑ is a signature rather than a stray numeral (the footnote says so).
- **2026-12-24** — Fourth routine run: read 220–224 on `reading/2026-12-24` (kephalaion 88 → 89 → 90, 163 lines), none skipped. All five validate "ok". No tool or
  skill change. Vocabulary: "Das 3. x in y über der Zeile" → `added-above` (`68b2f6e`), "Vor x zu ergänzen y?" → `conjecture` (`40196cb`), "zum zweiten Mal wohl
  Dittographie" → `dittography` and "x vor y wohl fehlerhaft" → `sic` (`a23f7b8`); ids unchanged; all TEI pages re-validated "ok" after each change (215 pages at the end).
  Kephalaion 88 ends at 221.17 with :—, 89 opens 221.18; 89 ends at 223.16 ("leer"), 90 opens 223.17 (three-line title). Dotted ϣ: 220.9, 222.12; none on 221, 223,
  224. Reconcile flags explained by margin-numeral feet, letter feet and tails, bracket feet, the colon of :— (221.17) and joined dots (224.30) (line notes). Caught before
  commit: 224.23 footnote reading cut by the crop (preview, §3.66). Decisions §4 (2026-12-24, fourth run). Residual risks: the half-tone Ε of 221.14 (could be a block),
  the broken eta of 223.21, the tick on ⲉ of 224.9, which tau of 220.2 is meant (counted as the third), the attribution of the 223.10 sic to the single dotted ⲛ̣, and the
  join bars at exactly 50 %.
- **2026-12-25** — Routine run: read 225–229 on `reading/2026-12-25` (kephalaion 90 → 91, 152 lines), none skipped. All five validate "ok". No tool, skill or
  vocabulary change. Kephalaion 90 ends at 228.4 ("leer", no end sign); 91 opens 228.5 (two-line title, margin numerals → 228.6, Ⲡⲁⲗⲓⲛ ⲁⲛ 228.8). Dotted ϣ: 225.26,
  228.3, 228.31; none on 226, 227, 229. Reconcile flags explained by letter feet and tails (226.13, 226.18), dots at line-centre height (228.12, 229.15), dots of area 5
  (228.31), a dot below the window (227.19), joined dots (227.20, 229.8) and a margin-numeral foot (227.22) (line notes). Caught before commit by the word check (§3.67):
  227.12 ⲛ̄ⲥⲉⲱ̣ⲥ̣ⲕ̣, 228.28 ϩⲁⲡⲥ̀, 229.22 ⲙⲙⲏ. Decisions §4 (2026-12-25). Residual risks: the high point inside the lacuna of 225.30 (could be a speck), the half-tone square
  Ε at 227.9/11 and 228.27 (could be blocks), the dot under the enlarged Ⲟ of 227.19, the oblique on kappa 227.27, the interline bar of 229.10 (which line it belongs to),
  the pale middot 228.4, and join bars at exactly 50 %.
- **2026-12-25** — Second routine run: read 230–234 on `reading/2026-12-25` (kephalaion 91 → 92, 154 lines), none skipped. All five validate "ok". Vocabulary:
  "x einmal zu streichen" → `correction` (`0d1d917`) and "Über dem Schriftspiegel etwas übergeschrieben" → `top-margin-line` (`10eab76`); ids unchanged; all 225 TEI
  pages re-validated "ok" after each change. No tool or skill change. Kephalaion 91 ends at 234.23 ("leer", no end sign); 92 opens 234.24 (four-line title). Dotted ϣ:
  230.5, 233.10, 234.12, 234.15; none on 231, 232. Reconcile flags explained by a hori tail end (230.30, 233.19), dots at line-centre height (231.25), dots of area < 6
  (232.3, 232.6, 234.31), feet of mu (232.13), joined or in-bowl dots (233.8, 234.12) (line notes). Caught before commit: 233.16 four dots drafted for three (§3.68).
  Decisions §4 (2026-12-25, second run). Residual risks: the pale high point 233.2 and middot 234.14 (could be specks), the half-tone line-end Ε of 233.21 (could be a
  block), which occurrence 230.10's footnote strikes, the placement of ⟨ⲧⲁ⟩/⟨ⲧ⟩ in 233.13, the ▪ of the 231.12 footnote, and join bars at exactly 50 %.
- **2026-12-26** — Routine run: read 235–239 on `reading/2026-12-26` (kephalaion 92 → 93 → 94, 155 lines), none skipped. All five validate "ok"; all 230 TEI
  pages re-validated "ok". No tool, skill or vocabulary change. Kephalaion 92 ends at 236.6 ("leer"), 93 opens 236.7 (three-line title); 93 ends at 239.2 ("leer"),
  94 opens 239.3. Dotted ϣ: 235.13, 237.1, 238.4; none on 236, 239. Footnotes: 235.1 (conjecture), 237.8 and 237.15 (corrections), 239.24 (correction); none on 236,
  238. Reconcile flags explained by dots at line-centre height, margin-numeral feet, descenders of the German "abgerieben" and the foot of an enlarged alpha (line
  notes). Caught before commit: 238.20 a dot run of six drafted as seven (reconcile, §3.23), 239.3 the bar of the centred numeral (tile sheet, §3.69), 237.27 ϩⲱϥ
  (word check). Decisions §4 (2026-12-26). Residual risks: the high bars of 239.2/15 (could belong to the line above), the pale mark in the dot run of 238.6 (could be an
  apostrophe), the merged-arm Ε at 235.19/26 (could be blocks), the placement of the indented "abgerieben" of 238.20/21, and join bars at exactly 50 %.
- **2026-12-27** — Routine run: read 240–243 on `reading/2026-12-27` (kephalaion 94 → 95, 119 lines); **244 skipped**: its lines 21 ff. are on the
  second-volume scan `keph_p244_cont.jpg` (1700×2200), which the tools cannot handle yet (§2); a partial page was not committed. All four validate "ok"; all
  234 TEI pages re-validated "ok". No tool, skill or vocabulary change. Kephalaion 94 ends at 240.12 with :—; 95 opens 240.13 (two-line title). Dotted ϣ: 241.22,
  243.5, 243.23; none on 240, 242. Footnotes: 240.15, 241.12, 241.17 (corrections), 243.27 (added-above); none on 242. Reconcile flags explained by dots at the band
  centre (241.12, 241.23, 242.16, 242.29, 243.15, 243.19, 243.24, 243.28), a dot one row above the window (242.11), a dot below it (243.11) and the colon of :—
  (240.12) (line notes). Decisions §4 (2026-12-27). Residual risks: the half-tone line-end nus of 241.16 and 242.10 (could be blocks), the interline bars ⲛ̅ⲥ̅ of
  240.24 and 241.20 (could cover nu only), the size test for the mid-line initials of 243.11 and 243.18, and join bars at exactly 50 %.
---

## 7. Signs and patterns to study

Through 239 (2026-12-26): no new signs on 235–239; counts unchanged.

Through 234 (2026-12-25, second run): `signs.py` reports 16 apostrophes, 25 blocks, 4 colons, 1 comma, 1 cross, 1 dash, 5 hatchings, 5 high points (233.2 new),
1 loop mark, 29 middots (234.14 new) and 4 points. No new signs on 230–232.

Through 229 (2026-12-25): `signs.py` reports 16 apostrophes, 25 blocks, 4 colons, 1 comma, 1 cross, 1 dash, 5 hatchings,
4 high points (225.30 new), 1 loop mark, 28 middots (228.4 new) and 4 points. Through 224: 3 high points and 27 middots. On 215–219: a block at a line start (219.8), middots 217.32 and 219.21 (the first at a line
start), and :— at the ends of kephalaia 86 (216.30) and 87 (218.32). No new occurrences in 182, 184–187, 189, 192–207, 209, 210, 212 or 214; one block on 208.25,
a middot (211.2) and an apostrophe (211.19) on 211, the end mark `:—` (213.20) and the first dash (213.27) on 213.

Marks the reading encodes but does not yet understand. The aim is to collect occurrences until a pattern shows; do not
guess a meaning before then. `python signs.py` lists every occurrence (page.line, neighbouring words, line end, end of
kephalaion, preceding blank). After each session, update the counts below and write down any pattern the list now
shows, with the occurrences that support it.

| Type | Draft | Occurrences (main list) | What the occurrences show so far |
|---|---|---|---|
| middot | `·` | 146.1, 146.4, 146.5, 146.18, 146.20, 146.22, 144.8, 125.9, 10.34, 29.26, 32.9, 40.26, 51.14, 52.12, 52.19, 61.20, 63.25, 71.9, 77.31, 96.25, 119.31, 159.33 | 146.1/4/5/18/20/22 six on one page (the most so far), pale points (grey 139–161) alone in a word space at mid-height, in the Babylonian catechumen's questions and the answers of kephalaion 57: after ⲧⲉⲝⲟⲩⲥⲓⲁ before the word written above the line ⲛ̄ⲛϭⲁⲙ (146.1, confirmed by the user), ⲁⲛ · ⲧⲉ, ⲉⲧⲟ · ⲛ̄ϫⲁⲓ̈ⲥ, ⲉⲧⲃⲉ · ⲉⲩ, ⲁⲩⲥⲃⲁⲕ · ϩⲛ̄, ⲙⲛ̄ · ⲡⲟⲩⲁⲓⲛⲉ — at clause or phrase boundaries, none at a section break; 144.8 a pale point (2 px, grey 161) alone in the word space after the imperative ⲁⲣⲓ before ϩⲛ̄ⲣⲱⲙⲉ, upper half of the x-height; 125.9 a very small pale point (grey 162) between ⲧϩⲉ and ⲧⲉ ("so it is"), the palest so far; 119.31 a small pale point right after ⲙ̄ⲛ̄ before ⲛⲧⲃⲛⲁⲩⲉ (darkest 139, as small as 77.31); mid-line between words (11×; 96.25 a large round point between two parallel clauses ϣⲁϥⲙⲁⲣⲟⲩ · ϣⲁϥⲥⲙⲛ̄, 20 px spaces on both sides; 77.31 a small point, area 6, between ⲛⲛϣⲏⲣⲉ and ⲙ̄ⲡⲧⲏⲩ, "the sons of the wind"; 71.9 a large round point between ⲉϥ and ⲡ̣ on a damaged line; 61.20 and 63.25 large round dots between clauses; 40.26, 51.14, 52.12 large round dots, area 32–44); 52.19 after ϣⲁⲁⲛⲏϩⲉ before "leer", mid-kephalaion; once at a line and kephalaion end (159.33) |
| colon | `⁚` | 146.16, 30.11, 36.26, 103.33 | 146.16 mid-line after ⲁⲡⲙ̄ⲫⲱⲥⲧⲏⲣ before the direct speech ϯⲧⲱⲃϩ, inside a section — the first colon not at a section or kephalaion end; 30.11, 36.26 at the end of a kephalaion, after the last word, no dash (contrast the end mark `:—`); 103.33 after ⲛ]ⲉ before "leer" at a section end inside kephalaion 39 (signs.py marks it as a kephalaion end only because it is the last line of the page) |
| point | `∙` | 34.12, 129.29 | 34.12 end of a kephalaion, after a word space; 129.29 on the baseline right before ⲟⲩⲛⲧⲉ ("there is"), after ⲛ̄ϩⲏⲧϥ̄ and a word space, mid-sentence at a clause boundary |
| block | `▪` | 143.29, 132.15, 121.31, 31.28, 33.20, 68.4, 73.3, 75.8, 83.5, 88.21, 93.30, 98.23, 101.9, 101.30, 108.8, 110.14, 114.5, 118.23 | 143.29 at a line start before ⲛ̣ⲉ̣ⲩ, mid-sentence where the sense needs ⲛ (dark left side, pale centre, 16 × 14 px), the seventh at a line start inside a sentence; 132.15 at a line start before ⲙ̣ⲙ̣ⲁ̣ϥ̣ ϩⲛ̄ ⲧϭⲁⲡ, mid-sentence (dark left side, pale centre, 7 × 13 px), the sixth at a line start inside a sentence; 121.31 at a line start before [ϩ]ⲛ̄ ⲧⲉⲡⲓⲑⲩⲙⲓⲁ, mid-sentence (frame darker on the right, pale centre, 9 × 15 px), the fifth at a line start inside a sentence; 118.23 at a line start before ⲉⲧⲙⲡⲥⲁⲛⲧⲡⲉ, mid-sentence (dark left side, pale right, 10 × 14 px), the fourth at a line start inside a sentence (73.3, 98.23, 114.5); 114.5 at a line start before ⲙⲡⲧⲣⲟⲭⲟⲥ, mid-sentence (dark frame, pale centre), as 73.3 and 98.23; 108.8 inside a restoration after two dots, at the dot pitch, before the restored ⲛⲉⲓ̈; 110.14 after five dots at the dot pitch before ⲛ̄ⲥⲗⲟ (both grey with a darker top and a lighter centre) — with 68.4 and 75.8 four blocks now stand in dot rows where a dot would be; 101.9 at a line start before ϩⲙ and 101.30 at a line end after ⲁⲛⲁⲕ (24 px space), both grey boxes with a darker left side, both where the sense calls for ⲉ (ⲟⲩ|ⲉ ϩⲙ ⲡⲕⲟⲥⲙⲟⲥ; ⲁⲛⲁⲕ ⲉ|[ⲧⲁⲓ]ⲉⲓⲣⲉ) — the block may stand for a letter the printer could not set or the editors could not read; 31.28, 33.20, 83.5 (after ⲁϫⲱϥ, a 22 px blank), 88.21 (after ⲧϩⲣⲧⲉ, a 30 px blank), 93.30 (after ⲉⲧⲙ̄ⲙⲉⲩ, a 20 px space, at a section end inside kephalaion 38) at a line end, mid-kephalaion; 68.4 and 75.8 inside a row of illegible dots where a dot would stand, before a word (ⲙⲙⲁϥ, ⲡⲣⲱⲙⲉ); 73.3 at a line start before [ⲙ]ⲡⲥⲏⲩ, after a section-ending line; 98.23 at a line start before ⲁⲛ (frame darker than the centre, 13 px), mid-sentence; three of five stand on damaged lines next to lost text; may be a printing mark, not the manuscript's |
| cross | `†` | 39.19 | line end after a 64 px blank, mid-kephalaion (9) |
| high-point | `˙` | 144.28, 58.29, 112.33 | 144.28 after ⲉⲧⲟⲩϫⲡⲟ before ⲙ̄ⲙⲁⲩ, wholly above the x-height, area 79 — much larger than the other two; 112.33 after ⲛⲏ before ⲉⲧⲁⲩⲉⲓ ("those who came"), above the upper right corner of ⲏ, area 6; 58.29 once, right after ⲩ of ⲛⲉⲩ before ⲁⲃⲁⲗ, mid-kephalaion, at the top of the x-height |
| apostrophe | `ʼ` | 27.1, 52.20, 54.10, 62.28, 76.9, 90.4, 103.4, 115.11, 118.2, 127.17 | 127.17 after the final ⲧ of ⲧⲱⲧ before ⲁϩⲟⲩⲛ — the fourth after a word-final ⲧ before a word beginning with ⲁ (90.4, 103.4, 118.2); 118.2 after the final ⲧ of ⲛⲉⲧⲥϩⲁⲛⲧ before ⲁⲣⲁⲩ, a raised comma — the third after a word-final ⲧ before a word beginning with ⲁ (90.4, 103.4); 115.11 after the final ⲟ of ⲟⲩⲱϣⲛϥⲧⲟ before ϩⲓ, a raised comma — the first after a vowel; 103.4 after the final ⲧ of ⲛⲁϩⲙⲉⲥⲧ before ⲁⲛⲟⲩⲑⲣⲟⲛⲟⲥ, a raised comma (as 90.4: twice after a word-final ⲧ before a word beginning with ⲁ); 90.4 after the final ⲧ of ⲛ̄ⲕⲧⲟⲩⲛⲟⲩⲓ̈ⲉⲧ before ⲁⲃⲁⲗ, a raised comma; after a letter at a word end or inside a word: after ⲧ (27.1, 52.20 ⲙⲡⲙⲁϩϣⲁⲙⲧʼ), after ϩ inside a restoration (54.10 [ϩʼⲣⲉⲧⲟⲩ], a thick raised stroke), after ⲡ before a restoration (62.28 ⲡ[ʼⲣⲏⲧⲉ]) — twice before ⲣ; 76.9 inside a run of lost dots after ⲉⲧⲁ[, so the letter before it is lost |
| loop-mark | `∾` | 62.27 | once, at the right edge of a line after ⲛⲧⲉϥϭⲓⲛⲉⲓ, mid-kephalaion (19), on a heavily damaged page |
| dicolon-dash | `§` | 64.1, 102.12, 120.20, 129.4, 183.9 | 129.4 after ⲡⲉⲧⲛⲁϣⲱⲡⲉ at the end of kephalaion 52, the colon close to the word (as 120.20) — the fourth `:—` at a kephalaion end; 120.20 after ⲁⲃⲁⲗ at the end of kephalaion 47, the colon close to the word; 183.9 and 102.12 (after ⲉⲧⲁⲕⲧⲉⲟⲩⲁϥ ⲁⲣⲁⲛ, end of kephalaion 38) at a kephalaion end; 64.1 mid-kephalaion (20), before a section opening with an enlarged ⲡ (ⲡⲁⲗⲓⲛ) |

Additions to the occurrence lists above since 2026-12-10:

| Type | New occurrences | Observation |
|---|---|---|
| middot | 161.10, 165.11 | 161.10 ends the line after ⲧⲏⲣⲟⲩ (kephalaion 65, not a chapter end); 165.11 stands mid-line between ⲡⲟⲩⲁⲓ̈ⲛⲉ and ⲡϫⲁϫⲉ (kephalaion 66). |
| point | 173.4 | Baseline point between ⲉⲧⲉ and ⲡⲙⲁⲛϫⲓϯⲡⲉ, mid-line in kephalaion 70. |
| point | 190.10 | After ⲉ̣ⲧ̣ⲡⲱⲣ, at the end of kephalaion 77. |
| block | 153.26, 154.20 | 153.26 starts a line before ⲛⲁⲧϣⲓ; 154.20 follows ⲛⲓⲁⲣⲭⲱⲛ at a line end, mid-kephalaion. |
| block | 188.9 | Dark left, pale right, after one dot and before ϩⲙ. The fifth at dot pitch (68.4, 75.8, 108.8, 110.14), here after a single dot. |
| block | 190.30 | One dot x573 then block x599 before ⲥⲉⲥⲱϫⲉ. Same shading and pitch as 188.9. |
| block | 191.13 | Starts the line at x568 before ⲁϥ[ⲧⲁⲩ]; darker at the upper left. |
| block | 208.25 | Starts the line at x529 before ⲉⲧⲃⲉ, after ⲟⲩⲙ̄ⲛ̄ⲧ[ⲛⲁ] ending l. 24; dark left, pale right, inside a sentence of kephalaion 85. |
| middot | 211.2 | Pale point (grey 156) alone in the word space after ⲁⲗⲗⲁ before ⲉϥⲥⲱⲩϩ, mid-sentence in kephalaion 85. |
| apostrophe | 211.19 | After ⲣⲉ (end of ⲁⲧⲙⲣ̄ⲣⲉ over the line end) before ⲉⲡⲉⲓⲇⲏ — the second after a word-final vowel (115.11). |
| dicolon-dash | 213.20 | After ⲛⲧⲟⲟⲧⲕ and a word space at the end of kephalaion 85. |
| block | 219.8 | Starts the line at x583 before ⲛϩⲛⲥⲉϫⲉ, inside a sentence of kephalaion 88; dark frame (grey 66–100), pale centre (225), 10 × 14 px. |
| middot | 217.32, 219.21 | 217.32 a pale point (grey 153) after ⲙⲙⲁⲥ before ϭⲓⲣⲁⲩ ϭⲓⲣⲉ; 219.21 a large round point (grey 34) at the line start before ⲉⲧⲕⲛⲉⲩ, the first middot opening a line. |
| dicolon-dash | 216.30, 218.32 | Both after a word space at the end of kephalaia 86 (ⲙ̄ⲯⲩⲭⲁⲩⲉ) and 87 (ⲙ̄ⲡⲟⲩⲁⲓ̈ⲛⲉ); the eighth and ninth :— at a kephalaion end. |
| dash | 213.27 | New type: a short horizontal stroke at mid-height, free before the opening bracket of [ⲡ]ⲁϫⲁⲓⲥ ("my lord"), at the start of the disciple's address in the first line after the ekthesis opening of kephalaion 86; one occurrence. |
| apostrophe | 166.4, 169.27 | 166.4 follows word-final ⲧ before ⲁⲛⲁⲕⲧⲓⲛ; 169.27 follows ⲧ in ⲙⲉⲥⲧ before ⲁⲡⲓ. |
| dicolon-dash | 151.4, 152.20, 155.5, 169.22 | All four stand at kephalaion ends, after the last word. |
| dicolon-dash | 191.8 | Immediately after the final word of kephalaion 78, followed by a printed blank. |
| apostrophe | 223.23 | After the final ⲧ of ⲉⲕⲁⲧⲟⲩⲛⲟⲩⲓ̈ⲉⲧ (over the line end, at the line start) before ⲁⲃⲁⲗ — the fifth after a word-final ⲧ before ⲁ (90.4, 103.4, 118.2, 127.17). |
| dicolon-dash | 221.17 | After ⲛⲉⲩⲉⲣⲏⲩ, written without a space, at the end of kephalaion 88. |
| high-point | 225.30 | Inside a lacuna, between the first and second lost dots before ]ⲉ̣ⲕⲥⲁⲩⲛⲉ; small (3 × 3 px), wholly above the x-height — the first sign inside a lacuna since 76.9 and 17.13. |
| middot | 228.4 | Pale point (grey 159) before ⲉⲧⲁⲛⲓⲧ after [ϩⲃⲏ]ⲩ̣ⲉ, in the last line of kephalaion 90, which then ends in "leer" with no end sign. |
| apostrophe | 179.1 | 179.1 at the start of the line before ⲁⲥⲣ̄ⲫⲑⲟⲛⲉ — the first apostrophe before, not after, a letter; small and raised. |
| comma | 180.31 | New type: a low oblique stroke on the baseline rising to the right, right after the closing bracket of [ⲟⲩⲁⲃⲉ] and before the dittography ϣⲟⲟⲡ ϩⲛ — it marks the point where the repeated words begin; one occurrence. |
| hatching | 157.7, 157.8, 158.5, 158.6, 158.8 | Printed cross-hatching inside words, encoded to preserve the damaged-page texture; not a punctuation sign. |
| high-point | 233.2 | Pale (grey 137), wholly above the x-height in the word space after ⲙ̄ⲡⲓⲥⲧⲟⲥ before ⲡⲕⲁⲧ[ⲏⲭⲟⲩ] ("the faithful catechumen"), mid-sentence in kephalaion 91. |
| middot | 234.14 | Pale point (grey 137) after ⲡϩⲉⲡ̣ before the bracket of [ⲉⲧⲧⲁ]ϫⲟ, mid-sentence in kephalaion 91; 4 px before the bracket. |

Kephalaia 9, 10 and 11 end on 042.23, 043.21 and 044.18 with no printed end sign (two of the three end lines are
damaged), so far the colon/point at a chapter end is the exception, not the rule (30.11, 34.12, 36.26 against 042–044).
Kephalaia 12, 13 and 14 end on 045.15, 046.12 and 047.21 with no end sign either (045.15 and 047.21 end in "leer").
Kephalaion 16 ends on 055.15 (a line of dots + "leer") with no end sign; kephalaia 17 and 18 end on 057.32 and 060.12 in lines of
dots, so whether they carried a sign cannot be seen. Pattern so far: a mark follows "ϣⲁⲁⲛⲏϩⲉ / ⲛⲁⲛⲏϩⲉ" (for ever) at
the end of a section three times — 30.11 colon (kephalaion end), 34.12 point (kephalaion end), 52.19 middle dot (section end before
"leer", mid-kephalaion); sections ending in "leer" without that formula carry none (50.22, 51.17, 53.17, 53.27, 54.9).

Kephalaia 19, 20 and 21 end on 063.18 (dots), 064.12 ("leer") and 065.13 with no end sign; 065.13 ends in ϣⲁ ⲁⲛⲏϩⲉ + "leer" and has
no mark, so the "ϣⲁⲁⲛⲏϩⲉ + mark" pattern above holds three times out of four. The end mark `:—` stands once at a section break
inside a kephalaion (64.1), so it is not only a chapter-end sign.

Kephalaia 22 and 23 end on 066.27 (a line of dots) and 070.7 (dots + "leer") with no end sign; whether 066.27 had one cannot be seen.
New sections inside kephalaion 23 open after "leer" with an enlarged letter in the same line (67.3 Ⲡⲉⲧⲉ, 67.16 Ϩⲁⲡⲣⲁ, 68.10 Ⲧⲟⲧⲉ) or
in ekthesis (67.23, 68.29, 69.7), and twice without an enlarged letter (69.16, 69.19 ⲙⲡⲥⲏⲩ ⲇⲉ ϩⲱⲱϥ); none carries a sign.

Kephalaion 24 (opened 70.8) runs through 071–075 without an end. Its sections open after "leer" with an enlarged letter on the same line
(71.3 Ⲧⲉⲓ, 71.4 Ⲧϩⲉ, 74.9 Ⲁⲗⲗⲁ, 75.3 [Ⲧⲉ], 75.16 Ⲡⲙⲁϩϣⲁⲙⲧ) or in ekthesis (71.19, 72.7, 72.28, 74.7, 75.13/20/24/32); 075 lists the
fathers as "the second … the third … the fourth … the fifth … the sixth" (ⲡⲙⲁϩⲥⲛⲉⲩ, ⲡⲙⲁϩϣⲁⲙⲧ, ⲡⲙⲁϩϥⲧⲁⲩ, ⲡⲙⲁϩϯⲟⲩ, ⲡⲙⲁϩⲥ[ⲁⲩ]) with an enlarged Ⲡ each time. None of these breaks carries a sign.

Kephalaia 24–27 end on 076.14 ("leer"), 076.25 (ϩⲙ̄ ⲡⲉϥⲕⲁⲓⲣⲟⲥ, the numeral follows), 077.21 (ϩⲙ ⲡⲙⲁⲛⲣⲉϣⲉ) and 079.12 ([ϣⲁ] ⲁⲛⲏϩⲉ + "leer")
with no end sign. 079.12 and 076.3 (ⲟⲩϣⲁⲁⲛⲏϩⲉ ⲧⲉ + "leer", a section end) are two more ϣⲁⲁⲛⲏϩⲉ endings without a mark, so the "ϣⲁⲁⲛⲏϩⲉ +
mark" pattern now holds three times out of six (30.11, 34.12, 52.19 against 65.13, 76.3, 79.12). Kephalaion 28 (the twelve judges) on 079–080
opens each judge with an enlarged Ⲡ (Ⲡⲙⲁϩ-…), in ekthesis (79.16, 79.23, 79.26, 79.29, 80.5) or in the line after "leer" (79.33, 80.9, 80.18,
80.25, 80.29), once at the line start without ekthesis (80.33); no break carries a sign.

Kephalaia 28–31 end on 081.20 (ϣⲁ ⲁⲛⲏϩⲉ + "leer"), 083.16 ("leer"), 084.4 and 085.18 (both the last word, no "leer") with no end sign:
the "ϣⲁⲁⲛⲏϩⲉ + mark" pattern now holds three times out of seven. In kephalaion 29 (the nine thrones, 081–083) and 32 (085) sections open with
an enlarged letter in ekthesis or after "leer", and also after an unmarked blank with an ordinary ⲡ (83.4, 83.8, 85.29); none carries a sign.

Kephalaia 32–37 end on 086.17, 086.30, 087.13 (all "leer"), 087.29 (the last word, no "leer"), 088.33 (ⲛ̄ϩⲏⲧϥ + "leer") and 089.17 ("leer") with no
end sign. On 088.34 a lone numeral ⲗⲋ is printed under the end of a section of kephalaion 36 with no title; its function is not clear (a repeated
chapter number before the next section?). Sections in 086–090 open with an enlarged letter in ekthesis or after "leer", or with an ordinary ⲡ
after "leer" (87.11, 89.31, 89.34); none carries a sign.

Kephalaion 38 (opened 89.18) runs through 090–095 without an end. Its sections open in ekthesis with an enlarged letter (92.1, 92.5, 92.7, 92.12, 92.24,
93.9, 93.16, 93.20, 93.29, 94.1, 94.17, 94.28), in the line after "leer" with an enlarged letter (94.6, 94.11, 94.22, 92.32 Ⲡⲁⲇⲁⲙⲁⲥ), after an unmarked
blank (94.33, 95.7), once in mid-line after an ordinary space (93.10) and once after "leer" without an enlarged letter (93.23). One break carries a block
(93.30, at a line end before [ⲧⲁϥ]ϣⲱⲡⲉ); the rest carry no sign.

Kephalaion 38 runs on through 096–100. Its sections open in ekthesis with an enlarged letter (96.22, 100.1, 100.15, 100.19, 99.30 restored Ⲛ̄), with an
ordinary ϯ in ekthesis (100.23), after "leer" with an enlarged letter on the same line (97.26, 98.15, 100.6) and after an unmarked blank of 49–77 px with an enlarged
Ⲉ, Ⲧ or restored Ⲡ (97.8, 99.2, 99.22, 99.23, 99.27, 100.11), twice in mid-line after an ordinary space (97.7, 97.21); none carries a sign.

Kephalaion 38 ends on 102.12 with the end mark `:—`, the second `:—` at a kephalaion end (183.9) and the first in this run of pages. Kephalaion 39 ends on 104.20 and
40 on 105.14 (ⲛ[ⲛⲁ]ⲛⲏϩⲉ + "leer") with no end sign; the "ϣⲁⲁⲛⲏϩⲉ + mark" pattern now holds three times out of eight (105.14 without a mark), and the section ends
102.3 (ϣⲁ ⲁⲛⲏϩⲉ + "leer") and 105.35 (ⲛ]ⲁⲛⲏϩⲉ + "leer") carry none either. 103.33 is a section end with a colon before "leer" (after ⲛⲉⲓ ⲛ]ⲉ, "these are they"),
the first colon not at a kephalaion end. Sections in 101–105 open in ekthesis with an enlarged or restored enlarged letter, after "leer" with an enlarged letter in the
same line (101.8, 102.19, 102.28, 103.10, 104.6, 105.1, 105.21, 105.24), after "leer" with an ordinary ⲡ (101.13, 103.2, 103.7), and in mid-line with an enlarged letter
after an ordinary space (101.31 Ⲙⲟⲩϩ, 105.32 Ⲡϩⲁⲩⲧ, 105.33 Ⲥⲉⲛⲁⲡⲁϣϥ); none carries a sign.

Kephalaion 41 ends on 106.20 with ϣⲁ ⲁⲛⲏϩⲉ, no "leer" and no sign: the "ϣⲁⲁⲛⲏϩⲉ + mark" pattern now holds three times out of nine. Kephalaion 42 (the three vessels, opened
106.21) runs to the end of 110; its sections open in ekthesis with an enlarged letter (106.24, 106.32, 109.1, 109.30, and on 110 the numbered "things" Ⲡⲙⲁϩⲥⲛⲉⲩ … Ⲡⲙⲁϩⲙⲛⲧⲟⲩⲉ,
each in ekthesis with an enlarged Ⲡ), after "leer" with an enlarged letter in the same line (110.5 Ⲉⲓⲥⲧⲉ, 110.15 Ⲡⲙⲁϩϥⲧⲁⲩ) or after an unmarked blank (107.26 Ⲉⲣⲉ, 108.24 Ϩⲛ);
none carries a sign.

Kephalaion 42 ends on 111.17 (ⲁⲣⲱⲧⲛⲉ + "leer") and 43 on 113.25 (ϫⲱⲃⲥ ⲛⲛⲕⲁϩ + "leer") with no end sign. Sections in 111–115 open in ekthesis with an enlarged or
restored enlarged letter (111.10, 20, 26, 31; 112.19; 115.1, 5, 11, 21; kephalaion 44 lists "the second", "the third" thing with Ⲡⲙⲁϩ-), after "leer" with an enlarged
letter in the same line (111.6, 112.24), at a line start without ekthesis (113.5 Ⲧⲟⲧⲉ), in mid-line after an ordinary space (114.3 Ⲛ̄ⲧⲁⲣⲉ) or after "leer" with an
ordinary letter (114.29, 115.26); one break carries a block (114.5, at the start of a line inside a sentence), the rest none.

Kephalaia 44, 45 and 46 end at the foot of p. 115 (dots + "leer"), on 117.9 (ⲉⲩⲁⲛϩ) and on 118.12 (ⲛⲃⲣ̄ⲣⲉ, the rest of the line empty) with no end sign; kephalaion 47 ends on 120.20 with `:—`, the third
`:—` at a kephalaion end (102.12, 120.20, 183.9). Kephalaia 45–48 all open with the numeral, a one- or two-line title without ornaments and the numerals in both margins of the title, then a line in
ekthesis with an enlarged Ⲙ, Ⲡ or Ⲡⲁⲗⲓⲛ. Their sections open with an enlarged Ϩⲁⲧⲉϩⲏ in ekthesis (116.7, 26, 34; 118.6) or in mid-line after an unmarked blank (117.1, 118.8), with an ordinary ϩ after
"leer" (116.11, 22) or after an ordinary space (117.28), with a restored enlarged letter in ekthesis (117.5, 18, 22, 32) and, in kephalaion 47 (the four great things), with Ⲧϣⲁⲣⲡ / Ⲧⲙⲁϩⲥⲛⲧⲉ /
Ⲧⲙⲁϩϣⲁⲙⲧⲉ / Ⲧⲙⲁϩϥⲧⲟ[ⲉ] (118.20, 23, 27, 31), three of them after "leer" in the same line; one break carries a block (118.23, at the start of the line before "leer"), the rest none.

Kephalaion 48 (the lihme, opened 120.21) runs through 121–124 and ends at the foot of 124 in a line of dots, so whether it had an end sign cannot be seen; 49 ends on 125.24 (ⲡⲧⲣⲟⲭⲟⲥ + "leer") with no sign. Kephalaia 49 and 50 open on 125 with a centred numeral, a title of one or two lines without ornaments, the numerals in both margins (between the two title lines on 125.26–27) and an ekthesis line with an enlarged or restored Ⲡ (Ⲡⲁϫⲉ, [Ⲡⲁⲗ]ⲓⲛ). Sections in 121–125 open in ekthesis with an enlarged Ⲡ or Ⲉ/Ⲧ (121.1, 121.13, 122.5, 122.16, 123.29, 125.8, 125.34), after "leer" with an enlarged Ⲡ in the same line (123.15) or an ordinary letter (121.18, 125.35), and in mid-line after an unmarked blank of 72 px with an enlarged Ⲧ (122.31); one break-adjacent line carries a block (121.31, mid-sentence), the rest no sign.

Kephalaion 50 ends on 126.29 (ⲛⲉⲁⲩ + "leer") and 51 on 127.23 (ⲛ̄ⲱⲛϩ + "leer") with no end sign; 52 ends on 129.4 with `:—`. Kephalaion 51 opens with a numeral and a title line with ornaments (126.30–31), 52 and 53 with titles without ornaments (127.25, 129.6), all with the numerals on the title line and an ekthesis line with an enlarged or restored Ⲡⲁⲗⲓⲛ. Sections in 126–130 open in ekthesis with an enlarged Ⲛ or Ⲕ (126.14, 126.26, 128.18, 130.14), after "leer" with an enlarged letter in the same line (126.10 Ⲡⲁⲗⲓⲛ, 129.20 Ⲧϩⲉ, 129.26 Ⲕⲁⲓⲅⲁⲣ) or with an ordinary or restored letter (126.3, 126.23, 126.27, 129.12, 129.28, 130.16); the only sign near a break is the point before ⲟⲩⲛⲧⲉ (129.29), inside a sentence.

Kephalaion 53 ends on 131.9 (ⲛ]ϩⲏⲧϥ̄ + "leer") and 54 on 133.3 (ⲁⲡⲛⲟⲩⲛ̣, the last word, no "leer") with no end sign. Kephalaia 54 and 55 open with a centred numeral
under a bar, a title of one or two lines without ornaments (55 with "leer" inside the title), the numerals in both margins (on the title line, or between the two
title lines under their own bars, 133.5) and an ekthesis line with a restored enlarged Ⲡ ([Ⲡⲁⲗⲓⲛ …]). Sections in 131–135 open in ekthesis with an enlarged or restored
enlarged letter (131.12, 132.6, 133.7, 133.21, 134.12, 135.27), after "leer" with an ordinary letter (131.27, 133.29, 135.7, 135.14), after an unmarked blank with an
enlarged letter (134.13 Ⲉⲣⲉ, 135.21 Ϩⲟⲧⲁⲛ, 135.24 Ⲉⲓⲥⲧⲉ) or with an ordinary ⲧ (135.29); one break carries a block (132.15, at the start of a line inside a sentence),
the rest none.

Kephalaion 55 ends on 137.11 with ⲡⲕⲟⲥⲙⲟⲥ (no "leer", no end sign); kephalaion 56 (Saklas and his powers) opens 137.12 with a centred numeral under a bar, a one-line
title without ornaments, the numerals in both margins of the title line (left in brackets) and an ekthesis line with a restored [Ⲡ]ⲁⲗ[ⲓⲛ]. Sections in 136–140 open in
ekthesis with an enlarged or restored enlarged letter (137.5, 137.23, 138.6, 138.20, 138.30, 139.25, 140.10, 140.16, 140.22, 140.27), after "leer" with an enlarged letter
(136.20 Ⲙ̄, 136.27 Ⲡ) or an ordinary one (137.8 Ⲕⲁⲧⲁ, 138.16 ⲉⲓⲥⲧⲉ), after an unmarked blank with an enlarged Ⲡ (136.23) and in mid-line after an ordinary
space with an enlarged Ⲥ (138.26, 139.16, 139.28). No break in 136–140 carries a sign.

Kephalaion 56 ends on 144.12 ("leer", no end sign); kephalaion 57 (the begetting of Adam) opens 144.13 with a centred numeral ⲛ̄ⲍ̄, a one-line title with ornaments,
the numerals in both margins of the title line and an ekthesis line Ⲡⲁⲗⲓⲛ ⲁⲛ (144.15). Sections in 141–145 open in ekthesis with an enlarged letter, a restored enlarged
letter or a restored ordinary ϯ (142.2, 142.12, 143.10 [Ⲛⲓ]ⲙⲉϣⲧⲉ, 143.24 [ϯ]ⲛⲟⲩ, 145.5 [Ⲛ]ⲧⲁϥ after "leer" at the end of 145.4), after "leer" in mid-line with an ordinary letter
(142.26 ϯⲛⲟⲩ ⲟⲩⲛ, 143.13 ϯⲛⲟⲩ ⲇⲉ, 144.19 [ⲁⲗⲗ]ⲁ) and after an unmarked blank with an enlarged Ⲉⲡⲉⲓⲇⲏ (144.22). No break in 141–145 carries a sign; the one block
(143.29) stands at a line start inside a sentence.

Kephalaion 57 ends on 147.20 (ⲁⲣⲁⲩ, the rest of the line blank) and 58 on 148.20 (ⲁⲃⲁⲗ ⲙ̄ⲡⲓⲱⲧ) with no "leer" and no end sign. Kephalaion 58 (the four who
grieve) opens 147.21 with a centred numeral ⲛ̄ⲏ̄, a one-line title with diples and the numerals on the title line, and the ekthesis [Ⲡ]ⲁⲗⲓⲛ ⲁⲛ; 59 (the elements that
wept) opens 148.21 with ⲛ̄ⲑ̄, a two-line title without ornaments (numerals between the title lines) and Ⲡⲁⲗⲓⲛ ⲁⲛ in ekthesis. Sections in 146–150 open after "leer"
in mid-line with an ordinary letter (146.1, 146.8, 148.7 ⲡⲙⲁϩϣⲁⲙⲧ, 150.23) or with an enlarged letter (146.15 Ⲡⲁⲗⲓⲛ, 147.17 Ⲛ̄ⲧⲁⲣⲉ), after an unmarked blank of 50–74 px
with an enlarged Ⲉ/Ⲡ (146.22, 146.25, 147.4, 147.5) or an ordinary ⲧ (147.25), in ekthesis with an enlarged or restored enlarged Ⲡ (147.31, 148.29, 149.4, 149.14, 149.29;
the numbered points of 58 and 59), and once at a line start after "leer" without an enlarged letter (150.17). No break in 146–150 carries a sign; the middle dots of
146 and the colon 146.16 stand inside sections.

Kephalaion 72 ends on 178.23 (ⲡϫⲁϫⲉ + "leer"), 73 on 180.26 (ϩⲓⲧⲉϥⲉϩⲏ + "leer") and 74 on 181.31 (ϣⲙⲟⲩⲛ ⲙⲙⲁ, with the next numeral on the same line) with no end
sign. Kephalaia 73 and 74 open with a centred numeral under a bar, a title of one or two lines without ornaments (numerals on the title line, or between the two title
lines) and an ekthesis line with an enlarged Ⲡⲁⲗⲓⲛ ⲁⲛ; 75 has a wholly restored, queried title. Sections in 177–181 open in ekthesis with an enlarged or restored
enlarged letter (177.1, 177.20, 177.27; 179.6; 180.30, 180.32; 181.12, 14, 16, 26, 30, 33), after "leer" in mid-line with an enlarged Ⲡ (181.3, 181.8, 181.20) or an
ordinary letter (177.30, 179.8), and after an unmarked blank with an enlarged Ⲧ (178.5); the only signs near a break are the comma at the start of a dittography
(180.31) and the line-start apostrophe (179.1).

Open questions: Are colon and point two forms of one chapter-end sign? Does the cross recur at section breaks? Are the
blocks the printer's or the editors'? Do the middle dots separate units of sense?

**About the printed Coptic (user observation, 2026-11-15).** The Coptic of this edition appears to be hand-drawn with
letter templates (stencils), not set in metal type. This explains why overlines vary in length and position (35.13 bar
displaced onto ⲡⲉ; strokes near the 50 % mark on ⲙⲛ, ϩⲛ, ⲛⲛ) and why some strokes and dots look blurred. Decision:
the ≥ 50 % rule stays, because it keeps the encoding the same on every page, and every measured percentage stays in
the `print` notes so that the borderline cases (45–55 %) can be re-judged together later. Shapes that vary between
copies of one letter (ϯ 17 px wide, the 39.19 cross 23 px) are compared on the same page.
