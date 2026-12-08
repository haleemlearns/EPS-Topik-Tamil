# EPS-Topik-Tamil

A Tamil-learner-friendly EPS-TOPIK resource. This repository currently contains a complete, editable presentation for **Chapter 01: Self Introduction**, adapted from the supplied EPS-TOPIK notes (pp. 50–59).

## Presentation

- `slides/EPS_TOPIK_Chapter_01_Self_Introduction.pptx` — 22-slide PowerPoint deck
- `scripts/build_chapter01_deck.py` — source generator
- `assets/chapter01/` — cropped visual assets from the supplied notes, used by the deck

The lesson covers introductions, country names, occupations, `입니다 / 입니까?`, `은 / 는`, pronunciation, first-meeting expressions, Korean greeting etiquette, reading and listening practice, answer keys, and a final speaking task.

## Rebuild

```bash
python -m pip install -r requirements.txt
python scripts/build_chapter01_deck.py
```

The deck is widescreen (16:9) and keeps its text and shapes editable in PowerPoint-compatible apps.
