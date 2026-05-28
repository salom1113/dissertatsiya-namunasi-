#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dissertatsiya barcha bo'limlarini bitta .docx fayliga birlashtirish
"""

import os
import re

# Barcha markdown fayllarni o'qish
fayllar = [
    "dissertatsiya_kirish.md",
    "dissertatsiya_1bob.md",
    "dissertatsiya_2bob.md",
    "dissertatsiya_3bob.md",
    "dissertatsiya_xulosa.md",
]

base_dir = "/projects/sandbox/dissertatsiya-namunasi-"

# Barcha matnni birlashtirish
full_text = ""
for fayl in fayllar:
    path = os.path.join(base_dir, fayl)
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    full_text += content + "\n\n"

# Bitta to'liq .md faylga saqlash
output_md = os.path.join(base_dir, "dissertatsiya_TOLIK.md")
with open(output_md, "w", encoding="utf-8") as f:
    f.write(full_text)

print(f"To'liq dissertatsiya saqlandi: {output_md}")
print(f"Jami belgilar soni: {len(full_text):,}")
print(f"Taxminiy bet soni: {len(full_text) // 2000} bet (2000 belgi/bet hisob-kitob)")

# Satrlarga bo'lib sanash
lines = full_text.split('\n')
words = full_text.split()
print(f"Satrlar soni: {len(lines):,}")
print(f"So'zlar soni: {len(words):,}")
print("\nFayllar muvaffaqiyatli birlashtirildi!")
