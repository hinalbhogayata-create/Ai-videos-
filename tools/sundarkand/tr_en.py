# -*- coding: utf-8 -*-
# en अनुवाद — भाग-फ़ाइलों en0..en3 से जोड़ा जाता है
import importlib
T = {}; F = []
for _m in ('en0', 'en1', 'en2', 'en3'):
    try: _x = importlib.import_module(_m)
    except ModuleNotFoundError: continue
    T.update(getattr(_x, 'T', {}))
    if getattr(_x, 'F', None): F = _x.F
