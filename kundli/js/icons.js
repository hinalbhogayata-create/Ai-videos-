/* icons.js — पारम्परिक रेखा-चिह्न (24×24) — window.Icon("home") पूरा SVG लौटाता है (PDF में भी चलता है) */
(function (root) {
  "use strict";
  const I = {
 "home": "<path d=\"M3 11l9-7 9 7\"/><path d=\"M5 10v10h14V10\"/><path d=\"M10 20v-5h4v5\"/><path d=\"M12 4V1.5\"/><path d=\"M12 1.5l3 1-3 1\"/>",
 "namaste": "<path d=\"M12 21V10c0-2.5-1-5-2.5-7C8.5 5 8 7.5 8 10v5l-3.5 3.5\"/><path d=\"M12 21V10c0-2.5 1-5 2.5-7 1 2 1.5 4.5 1.5 7v5l3.5 3.5\"/>",
 "diya": "<path d=\"M3 13.5c2 4 5.5 6 9 6s7-2 9-6z\"/><path d=\"M12 13.5c-2.2-2-1.4-5.2 0-8 1.4 2.8 2.2 6 0 8z\"/><path d=\"M8 21h8\"/>",
 "calendar": "<rect x=\"3\" y=\"5\" width=\"18\" height=\"16\" rx=\"2\"/><path d=\"M3 10h18M8 3v4M16 3v4\"/><circle cx=\"12\" cy=\"15.5\" r=\"1.6\"/>",
 "kundli": "<rect x=\"3\" y=\"3\" width=\"18\" height=\"18\" rx=\"1\"/><path d=\"M3 3l18 18M21 3L3 21\"/><path d=\"M12 3l9 9-9 9-9-9z\"/>",
 "mail": "<rect x=\"3\" y=\"5\" width=\"18\" height=\"14\" rx=\"2\"/><path d=\"M3 7l9 6 9-6\"/>",
 "key": "<circle cx=\"8\" cy=\"12\" r=\"4\"/><path d=\"M12 12h9M17.5 12v3M20.5 12v2\"/>",
 "logout": "<path d=\"M10 4H5v16h5\"/><path d=\"M14 8l4 4-4 4M18 12H9\"/>",
 "om": "<text x=\"12\" y=\"17.5\" font-size=\"15\" text-anchor=\"middle\" fill=\"currentColor\" stroke=\"none\" font-family=\"Tiro Devanagari Hindi, serif\">ॐ</text>",
 "rings": "<circle cx=\"9\" cy=\"14.5\" r=\"5\"/><circle cx=\"15\" cy=\"14.5\" r=\"5\"/><path d=\"M15 9.5l-1.6-2.2h3.2z\"/>",
 "prashna": "<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M9.5 9.5a2.5 2.5 0 1 1 3.6 2.2c-.8.4-1.1 1-1.1 1.8\"/><circle cx=\"12\" cy=\"17\" r=\".7\" fill=\"currentColor\"/>",
 "compass": "<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M15.5 8.5l-2 5-5 2 2-5z\"/>",
 "star": "<path d=\"M12 3l2.2 6.2H21l-5.4 3.9 2.1 6.4L12 15.6l-5.7 3.9 2.1-6.4L3 9.2h6.8z\"/>",
 "groom": "<circle cx=\"12\" cy=\"8.5\" r=\"3.3\"/><path d=\"M8.2 7.2c.4-3 7.2-3 7.6 0\"/><path d=\"M12 3.2v1.3\"/><path d=\"M5 21c0-4 3-6.8 7-6.8s7 2.8 7 6.8\"/>",
 "bride": "<circle cx=\"12\" cy=\"8.5\" r=\"3.3\"/><path d=\"M7 11c-.5-6 10.5-6 10 0v3\"/><path d=\"M5 21c1-4 3.5-6.3 7-6.3s6 2.3 7 6.3\"/>",
 "clock": "<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M12 7v5l3.2 2\"/>",
 "warn": "<path d=\"M12 3.5l9.5 17h-19z\"/><path d=\"M12 10v4.5\"/><circle cx=\"12\" cy=\"17.3\" r=\".6\" fill=\"currentColor\"/>",
 "hourglass": "<path d=\"M7 3h10M7 21h10\"/><path d=\"M8 3c0 4.5 8 5 8 9s-8 4.5-8 9\"/><path d=\"M16 3c0 4.5-8 5-8 9s8 4.5 8 9\"/>",
 "download": "<path d=\"M12 3v12M7 10l5 5 5-5\"/><path d=\"M4 17v3h16v-3\"/>",
 "edit": "<path d=\"M4 20h4L20 8l-4-4L4 16z\"/><path d=\"M13.5 6.5l4 4\"/>",
 "scroll": "<path d=\"M7 3h11a2 2 0 0 1 2 2v2H9\"/><path d=\"M7 3a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V7\"/><path d=\"M9 11h7M9 15h7\"/>",
 "lotus": "<path d=\"M12 20c-4.5 0-8.2-3-9-7 4.3 0 7.4 2.5 9 7z\"/><path d=\"M12 20c4.5 0 8.2-3 9-7-4.3 0-7.4 2.5-9 7z\"/><path d=\"M12 20c-2.4-3.4-2.4-7.6 0-12 2.4 4.4 2.4 8.6 0 12z\"/>",
 "shield": "<path d=\"M12 3l8 3v6c0 5-3.6 8-8 9-4.4-1-8-4-8-9V6z\"/><path d=\"M9 12l2 2 4-4\"/>",
 "book": "<path d=\"M3 5c3-1.2 6-1 9 1v14c-3-2-6-2.2-9-1z\"/><path d=\"M21 5c-3-1.2-6-1-9 1v14c3-2 6-2.2 9-1z\"/>",
 "orbit": "<circle cx=\"12\" cy=\"12\" r=\"3\"/><ellipse cx=\"12\" cy=\"12\" rx=\"9.5\" ry=\"4.2\" transform=\"rotate(-22 12 12)\"/><circle cx=\"20\" cy=\"8.5\" r=\"1.2\" fill=\"currentColor\"/>",
 "granth": "<path d=\"M5 5h13a2 2 0 0 1 0 4H7\"/><path d=\"M5 5a2 2 0 0 0 0 4h2v9a2 2 0 0 0 2 2h10a2 2 0 0 0 0-4H9\"/><path d=\"M11 12h5\"/>",
 "table": "<rect x=\"3\" y=\"4\" width=\"18\" height=\"16\" rx=\"1.5\"/><path d=\"M3 9.5h18M3 15h18M9.5 4v16\"/>",
 "books": "<rect x=\"3\" y=\"4\" width=\"5\" height=\"16\" rx=\"1\"/><rect x=\"9.5\" y=\"4\" width=\"5\" height=\"16\" rx=\"1\"/><path d=\"M16 5.2l4.4-1.2 3 15.2-4.4 1.2z\" transform=\"translate(-2 0)\"/>",
 "sunmoon": "<circle cx=\"12\" cy=\"12\" r=\"4.2\"/><path d=\"M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6\"/>",
 "kalash": "<path d=\"M8 8h8\"/><path d=\"M9 8c-3 2-4 5-3 8 1 3 4 4 6 4s5-1 6-4c1-3 0-6-3-8\"/><path d=\"M9 8l1-2h4l1 2\"/><path d=\"M12 6c-1.5-1.5-1-3.5 0-4.5 1 1 1.5 3 0 4.5z\"/>",
 "user": "<circle cx=\"12\" cy=\"8\" r=\"3.8\"/><path d=\"M4.5 21c0-4.2 3.4-7 7.5-7s7.5 2.8 7.5 7\"/>",
 "send": "<path d=\"M3 11l18-8-6 18-3-7z\"/><path d=\"M12 14l9-11\"/>",
 "chart": "<path d=\"M4 20V10M10 20V4M16 20v-7M22 20H2\"/>",
 "check": "<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M8 12.5l2.7 2.7L16.5 9.5\"/>"
};
  root.Icon = (n, cls = "ic") => I[n] ? `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[n]}</svg>` : "";
  root.ICONS = I;
})(window);
