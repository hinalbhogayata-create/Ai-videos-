#!/usr/bin/env bash
# पूरी वेबसाइट की स्वास्थ्य-जाँच। उपयोग: tools/check/run_all.sh <gh-pages checkout की directory>
# Full site health check. Usage: tools/check/run_all.sh /path/to/gh-pages-checkout
set -u
SITE=$(cd "${1:?gh-pages checkout dir}" && pwd); export SITE
HERE=$(cd "$(dirname "$0")" && pwd)
python3 -m http.server 8765 --directory "$SITE" >/dev/null 2>&1 & SRV=$!; until curl -s -o /dev/null localhost:8765/; do sleep 1; done
(cd "$SITE" && git ls-files '*.html' | grep -v '^google') > /tmp/allpages.txt
export PAGES=/tmp/allpages.txt
echo "### 1. सभी पेज (errors / broken links / overflow) — only problems are listed"
node "$HERE/crawl.js" $(cat /tmp/allpages.txt) | grep -v " ok$" || true
echo "### 2. ताला (lock) — granthalaya: must be locked, also after wrong password"
node "$HERE/lk.js"
echo "### 3. बिना पासवर्ड आगंतुक क्या देखता है (fresh visitor view)"
node "$HERE/fin.js"
echo "### 4. पोर्टल/मुहूर्त/नामकरण — wrong password must not open"
node "$HERE/fin2.js"
kill $SRV 2>/dev/null || true
