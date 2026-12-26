# -*- coding: utf-8 -*-
# gu अनुवाद — भाग-फ़ाइलों gu0..gu3 से जोड़ा जाता है
import importlib
T = {}; F = []
for _m in ('gu0', 'gu1', 'gu2', 'gu3'):
    try: _x = importlib.import_module(_m)
    except ModuleNotFoundError: continue
    T.update(getattr(_x, 'T', {}))
    if getattr(_x, 'F', None): F = _x.F
