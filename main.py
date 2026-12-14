import os

# Lychee-Lift: split-dose citrus keeps the opening sparkling.
# Extra lychee in the heart keeps the May rose bright, not powdery.

ENTRY = """Lychee-Lift, Coco Mademoiselle-inspired (10ml spray, ready tonight)
Need: 10ml glass spray bottle, dropper, teaspoon; perfumer's alcohol or high-proof vodka; distilled water; craft-shop fragrance oils. No heat.
1 Base: 2 drops patchouli, 1 vetiver, 3 vanilla, 3 white musk. Swirl.
2 Heart: 5 lychee, 4 May rose, 3 jasmine. Swirl. Extra lychee keeps rose bright, not powdery.
3 Top, half now: 3 Sicilian orange, 2 bergamot.
4 Add 8ml alcohol, cap, shake 30 sec, top to 10ml with distilled water, shake again.
5 Rest 2h, add last 2 orange + 2 bergamot—late citrus stays sparkling—shake, wear tonight; rounder tomorrow. Too sharp? +2 vanilla. Too sweet? +2 bergamot.
2 sprays, don't rub wrists. Opens citrus, blooms rose-lychee, dries warm musk. Patch-test; keep from flame/eyes."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
