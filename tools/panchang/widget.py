#!/usr/bin/env python3
"""Generate the Scriptable (iOS) home-screen widget script for the sankalp panchang.
Prints the JS. Widget parameter: 'in' = India (IST), anything else = UK."""
import os
PK = open(os.path.join(os.path.dirname(__file__), 'pk.js'), encoding='utf-8').read().strip()
JS = r'''// Niyati - Sankalp Panchang widget for Scriptable (iPhone)
// Widget Parameter: in = India (IST), empty = UK
const window = {};
%s
const P = window.PK;
const APP = 'https://www.niyatiweddings.co.uk/granthalaya/aaj-ka-panchang/';
const par = ((typeof args !== 'undefined' && args.widgetParameter) || '').trim().toLowerCase();
const IN = par === 'in' || par === 'india' || par === 'भारत';
const L = IN ? {tz:'Asia/Kolkata',lat:23.1765,lon:75.7885,n:'भारत'} : {tz:'Europe/London',lat:51.5072,lon:-0.1276,n:'UK'};
function civ(ms){const o={};new Intl.DateTimeFormat('en-GB',{timeZone:L.tz,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'}).formatToParts(new Date(ms)).forEach(p=>{o[p.type]=p.value});return o}
const now = Date.now(), o = civ(now), c = P.compute(now,{y:+o.year,m:+o.month,d:+o.day},L.lat,L.lon);
const pk = c.paksha ? 'कृष्ण' : 'शुक्ल', mA = (c.adhik?'अधिक ':'') + c.masa;
const dateLine = o.day+'-'+o.month+'-'+o.year+' '+mA+', '+pk+', '+c.tithi+', '+c.vaarN;
const sankalp = P.sakaWords(c.saka)+' श्री शालिवाहन-शके अस्मिन्वर्तमाने '+c.sakaName+'नाम संवत्सरे, '+P.vikWords(c.vikG)+' विक्रमाब्धे '+c.vikName+'नाम संवत्सरे, '+c.ayana+' '+c.ritu+'-ऋतौ, '+mA+'-मासे, '+pk+'-पक्षे, '+c.tithiLoc+' - तिथौ, '+c.vaar+' -वासरे '+c.naks+' - नक्षत्रे, '+c.yoga+' -योगे, '+c.kar1+' परं '+c.kar2+' – करणे – सुमुहूर्ते '+c.moonR+' -राशिस्थिते चन्द्रे, '+c.sunR+'–राशिस्थिते सूर्ये, '+c.jupR+'–राशिस्थिते देवगुरौ';
const SAF = new Color('#f3c15a'), CREAM = new Color('#fff3dc'), SOFT = new Color('#ffe2b4');
const fam = (typeof config !== 'undefined' && config.widgetFamily) || 'large';
const w = new ListWidget();
const g = new LinearGradient(); g.colors = [new Color('#4e100c'), new Color('#2c0705')]; g.locations = [0,1]; w.backgroundGradient = g;
w.url = APP; w.setPadding(12,14,12,14);
w.refreshAfterDate = new Date(now + 15*60000);
function t(s,size,col,bold,lines){const x=w.addText(s);x.font=bold?Font.boldSystemFont(size):Font.systemFont(size);x.textColor=col;x.minimumScaleFactor=0.5;if(lines)x.lineLimit=lines;return x}
if (fam === 'small') {
  t('सङ्कल्प · '+L.n, 10, SAF, true, 1); w.addSpacer(4);
  t(pk+' '+c.tithi, 20, CREAM, true, 1);
  t(mA+' · '+c.vaarN, 12, SOFT, false, 1); w.addSpacer(4);
  t(c.naks+' नक्षत्र', 12, CREAM, false, 1);
  t('चन्द्र: '+c.moonR, 12, CREAM, false, 1);
} else if (fam === 'medium') {
  t('सङ्कल्प पञ्चाङ्ग · '+L.n+' · '+o.hour+':'+o.minute, 11, SAF, true, 1); w.addSpacer(3);
  t(dateLine, 15, CREAM, true, 2); w.addSpacer(4);
  t(c.tithiLoc+' तिथौ, '+c.vaar+' वासरे, '+c.naks+' नक्षत्रे, '+c.yoga+' योगे, '+c.kar1+' परं '+c.kar2+' करणे, '+c.moonR+' राशिस्थिते चन्द्रे, '+c.sunR+' राशिस्थिते सूर्ये, '+c.jupR+' राशिस्थिते देवगुरौ', 13, SOFT, false, 0);
} else {
  t('सङ्कल्प पञ्चाङ्ग (अमान्त) · '+L.n+' · '+o.hour+':'+o.minute, 11, SAF, true, 1); w.addSpacer(3);
  t(dateLine, 15, CREAM, true, 2);
  t('गुजराती संवत '+String(c.vikG).replace(/[0-9]/g,d=>'०१२३४५६७८९'[d]), 11, SOFT, false, 1); w.addSpacer(6);
  t(sankalp, 15, CREAM, false, 0);
}
w.addSpacer();
if (typeof config !== 'undefined' && config.runsInWidget) Script.setWidget(w); else if (fam==='small') w.presentSmall(); else if (fam==='medium') w.presentMedium(); else w.presentLarge();
Script.complete();
''' % PK
import re as _re
# keep the script pure ASCII so copy/paste can never garble Devanagari: every non-ASCII char -> \uXXXX
JS = _re.sub(r'[^\x00-\x7f]', lambda m: '\\u%04x' % ord(m.group(0)), JS)
if __name__ == '__main__': print(JS)
