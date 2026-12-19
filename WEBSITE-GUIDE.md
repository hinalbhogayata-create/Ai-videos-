# Niyati website — संपूर्ण मार्गदर्शिका (guide)

Live site: **https://www.niyatiweddings.co.uk** — served by GitHub Pages from the **`gh-pages`** branch of this repository.
Never delete the `gh-pages` or `main` branches.

## 1. What is where (gh-pages branch)

| Part | Path | Who can see it |
|---|---|---|
| Main website | `index.html`, `weddings.html`, `pujas.html`, `acharyas.html`, `gallery.html`, `contact.html` | Everyone (indexed by Google) |
| Kundli — Niyati Jyotish Karyalaya | `kundli/` | Everyone sees the request form; the kundli tools need the acharya password |
| Pandit Portal | `portal.html` | Password only (link list is AES-encrypted; built with `portal_build.py` on branch `claude/inspiring-mendel-3m8qxw`) |
| Muhurat & Panchang | `muhurat/` | Password only |
| Namkaran Sanskar | `namkaran/` | Password only |
| Granthalaya (library) | `granthalaya/index.html` | Password only |
| — Shrimad Bhagavad Gita | `granthalaya/shrimad-bhagavad-gita/` | Password only (offline app) |
| — Shrimad Bhagavat Saptah | `granthalaya/shrimad-bhagavat/` | Password only |
| — Vedic Vivah Paddhati | `granthalaya/vivah-paddhati/` | Password only (offline app) |
| — Nitya Tarpan Vidhi | `granthalaya/nitya-tarpan-vidhi/` | Password only |
| — Dakshin Puja Paddhati | `granthalaya/dakshin-puja-paddhati/` | Password only |
| — Shrichakra Nityarchan | `granthalaya/shrichakra-nityarchan/` | Password only (offline app) |

`robots.txt` keeps `/portal.html`, `/muhurat/`, `/namkaran/`, `/granthalaya/` out of Google; every private page also has `noindex`.

**Owner's rules (must always hold):**
- Every granth stays behind the password lock — no public copy, not even Shrimad Bhagavat.
- Only the owner may change the site (GitHub write access). Visitors with the password can only read.
- Guru ji's cutout appears in the granths and Kundli, never on the main website pages.
- Design must stay professional: small corner menu button, no big bars over content.

## 2. Shared pieces injected into every granth page (tools in `tools/`)

| Piece | Marker in HTML | Tool |
|---|---|---|
| Password lock (client-side, SHA-256 hash, `localStorage['niyati-acharya']`) | `<div id="nLock">` | copied from `granthalaya/nitya-tarpan-vidhi/index.html` by the publish scripts |
| Top strip: "‹ मुख्य वेबसाइट" + हिन्दी/संस्कृतम् switch | `<!--sa--> … <!--/sa-->` | `tools/sa_inject.py` (+ `tools/sa_snip.html`) |
| Corner menu (•••): वेबसाइट / ग्रंथालय / पोर्टल; lock-screen buttons | `<!--nb--> … <!--/nb-->` | `tools/ui.py` |
| Footer: Niyati logo, Facebook / WhatsApp / Instagram / YouTube / website, Google review | `<!--nf--> … <!--/nf-->`, CSS `<!--nfc-->` | `tools/footer/inject.py` |
| Auto-update (page reloads once when a new version is published) | `<!--au--> … <!--/au-->` | `tools/au.py <new-version>` — **run after every change**, bumps `granthalaya/version.json` |

The offline apps (Gita, Vivah, Shrichakra) have `sw.js`; bump the cache name (`gita-vN`, `vivah-vN`, `shrichakra-vN`) when their files change.

## 3. Sources and builders (this branch)

- `bhagavat/index.html` — Bhagavat page source (data in `const DAYS=[…]`), banner `bhagavat/banner.webp`.
- `gita/` — Gita builder: `topics.py`, `data1-3.py`, `build2.py` → `folders.json`, `gita_app.py` → app HTML; `gpub2.py` publishes.
- `tools/build/` — older builders (Vivah app, Shrichakra app, granthalaya index, guru banner patches). After rebuilding a page, re-run the injectors in section 2.

## 4. Health check

```bash
git worktree add /tmp/site origin/gh-pages      # or any gh-pages checkout
tools/check/run_all.sh /tmp/site
```
It serves the site locally and checks: every page loads with no JS errors, no broken internal links, no sideways scrolling (390 px and 1280 px); all granths stay locked (also after a wrong password); what a visitor without a password sees; portal / muhurat / namkaran refuse a wrong password.

## 5. Contacts used in the site footer

WhatsApp +44 7741 922710 · Facebook (main) `share/1cdMddd8Li`, (Jyotish) `share/19thWwqmyD` · Instagram `uk_hindu_priest_service` · YouTube `@acharya_shree_hinalbhai` · Google review `g.page/r/CXJyZFwRMldxEBM/review`.

## Claude के बिना चलना (Independence)

The website runs entirely on GitHub Pages (branch `gh-pages`, domain niyatiweddings.co.uk). Nothing on it calls Claude or any paid API:
- Every page is static HTML/JS; panchang, muhurat, kundli and vastu are calculated in the browser.
- Vastu room detection uses Tesseract.js OCR hosted on the site itself (`granthalaya/vastu/ocr/`), and the map library (Leaflet) is hosted in `granthalaya/vastu/leaflet/`.
- Pages that used to live only as Claude artifacts or Claude Docs are copied into the locked Granthalaya (sources in `tools/claude_export/src/`, built by `tools/claude_export/build.py`, which `tools/au.py` runs).
- Old claude.ai links inside the encrypted portal list are redirected to the website copies when the portal opens (`CLMAP` in `portal.html`).
- The Shri Chakra "edit/comment" button now opens WhatsApp (07459088180) with the selected text instead of Claude comments.

Things that still need the outside world (all free, none is Claude): GitHub Pages hosting, the domain renewal, Google Fonts, OpenStreetMap/ArcGIS map tiles and city search (open-meteo / nominatim), WhatsApp links.
Printed-panchang dates (`muhurat/panchang_dates.js`, `vivah_panchang.js`) cover 2026–2028 and must be typed in for later years; the computed muhurats continue automatically.
The Claude scheduled tasks (weekly site check, EHMCC bhajan tasks, visa check) only stop if the Claude account stops — the website itself keeps working.
