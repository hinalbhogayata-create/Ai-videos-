# Reference texts — sources and editions

These are plain UTF-8 reference texts for checking the shlokas on `bhagavat/index.html`. The page itself is not changed by them.

| File | What | Verses | Numbering marker |
|---|---|---|---|
| `bhagavata.txt` | Shrimad Bhagavata Purana, Skandhas 1–12, Devanagari (main reference) | 14,092 | `[SS.AA.VVV]` before each verse, `॥ SS.AA.VVV ॥` at its end |
| `bhagavata-gretil-iast.txt` | The GRETIL source file exactly as downloaded (IAST) | — | `// bhp_SS.AA.VVV //` |
| `bhagavata-witness2-snskrt.txt` | Second, independent Devanagari text, Skandhas 1–12 | 13,703 | `[S.A.V]` |
| `mahatmya.txt` | Shrimad Bhagavata Mahatmya (Padma Purana), adhyayas 1–6, Devanagari | 510 | `[13.A.V]` (13 = Mahatmya) |
| `gita.txt` | Shrimad Bhagavad Gita, Devanagari | 701 | `[BG AA.VVV]` |

## 1. `bhagavata.txt` and `bhagavata-gretil-iast.txt` (main reference)

- **Source:** GRETIL (Göttingen Register of Electronic Texts in Indian Languages), SUB Göttingen.
  - URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhAgavatapurANa.txt
  - TEI original: http://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_bhAgavatapurANa.xml
- **Edition:** "Bhagavata-Puranam (Skandhas 1–12)". Data entry and contribution by Ulrich Stiehl (legacy files `bhp1-12u.htm`, 2006); TEI version dated 2020-07-31. GRETIL does not name a printed edition.
- **Licence:** CC BY-NC-SA 4.0.
- **Download:** 2026-12-10. SHA-256 of the raw file: `f2a68ca4d3233629bc3663903c88e0ca0cfc382b03fcb1a1384e3942a4732254`.
- `bhagavata-gretil-iast.txt` is that file byte-for-byte.
- `bhagavata.txt` is the same text converted to Devanagari by `tools/iast2dev.py` and `tools/restructure.py`. The conversion is mechanical: no words were changed. It does the following:
  - IAST is converted letter by letter. `'` becomes `ऽ`, `/` becomes `।` and `//` becomes `॥`.
  - GRETIL's word-joining hyphens are removed.
  - GRETIL often splits words at sandhi with a space (for example `मनश् चक्रे`), especially from Skandha 3 onward. These spaces are kept, so compare texts with spaces ignored.
  - Speaker lines such as `(श्रीशुक उवाच)` are put in brackets on their own line above the verse.
  - Long-metre verses (GRETIL marks them with `*`) repeat their first half-line in the source; the repeat is removed. They are written in 4 lines.
  - Prose passages (Skandha 5 etc.) stay as one paragraph per number.

### Numbering corrections and known quirks

Four mislabelled runs in the GRETIL source were renumbered from their position and content in `bhagavata.txt`. The raw IAST file keeps the original labels.

| In GRETIL | Corrected to |
|---|---|
| `03.32.022`–`03.32.048` (the run before the real 3.32.001) | `03.31.022`–`03.31.048` |
| `07.09.047` (placed between 7.10.46 and 7.10.48) | `07.10.047` |
| `08.08.003` (inside 8.7) | `08.07.003` |
| `09.10.020` (the second one, inside 9.11) | `09.11.020` |

Some numbers still appear twice, because GRETIL numbers these passages differently from the Gita Press edition. Both verses are kept:

- `04.29.046`, `04.29.047`, `04.29.076`, `04.29.077`: GRETIL has extra verses in 4.29, so verse numbers later in that chapter can be off by about 2–4 against Gita Press.
- `05.26.002`

Other numbering differences to expect against Gita Press:

- Prose chapters (Skandha 5) and some chapter ends can be numbered slightly differently.
- Totals per skandha differ a little from Gita Press (for example, Skandha 10 here has 3,936 verses). If a verse is not found at its exact number, search for its text within ±5 numbers, or check `bhagavata-witness2-snskrt.txt`.

## 2. `bhagavata-witness2-snskrt.txt` and `mahatmya.txt`

- **Source:** Hugging Face dataset `snskrt/Shrimad_Bhagvat_Puran`, file `0_Shrimad_Bhagvat_Puran.csv` (fields: Number, Sanskrit, Transliteration; 14,213 rows).
  - URL: https://huggingface.co/datasets/snskrt/Shrimad_Bhagvat_Puran
  - The dataset does not name a printed edition. Its Devanagari has dandas and Gita Press–style sandhi.
- Rows numbered `13.x.y` are the **Shrimad Bhagavata Mahatmya** (Padma Purana, 6 adhyayas: 81 + 77 + 75 + 82 + 91 + 104 verses). They are written to `mahatmya.txt`.
- The text is given as is, with a line break after each `।`. Some numbers in this dataset are irregular, so use it as a second witness for wording, not for numbering.

## 3. `gita.txt`

- **Source:** the verse file `app/src/main/assets/verse.json` of the open-source app repository https://github.com/vimalcvs/Bhagavata-Purana.
  - This is the widely used Bhagavad Gita JSON dataset (the same data as the bhagavadgita.io / Gita API project, with Devanagari text in the style of the IIT Kanpur Gita Supersite).
  - All 18 chapters, 701 verses (this count includes 13.1, "प्रकृतिं पुरुषं चैव…").
- The text is reproduced as is. Only the trailing `।।1.1।।` number was replaced by the marker `॥ BG 01.001 ॥`.
- GRETIL has only a Gita with Shankara's commentary, and only for chapters 1–17, so it was not used for this file.

## Not used

- sanskritdocuments.org (`bhagpur*.itx`) returned HTTP 403 from this environment.
- The Gita Press Gorakhpur printed edition (2 vols.) was used earlier for the page's own verse checks; see `bhagavat/praman-report.md`. It is a scanned book, not a plain-text source, so it is not reproduced here.
