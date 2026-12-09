# EPS-Topik-Tamil

தமிழ் வழியாக Korean கற்றுக்கொள்ள உதவும் EPS-TOPIK வளங்கள். இந்த repository-ல் **Chapter 01 · Self Introduction** இணையப் பாடமும், அதற்கான editable PowerPoint deck-மும் உள்ளன.

## Website — இணையப் பாடம்

- `index.html` — தமிழ் வழி பாடம்: அறிமுகம், இலக்கணம், சொற்கள், உரையாடல், வாசிப்பு/கேட்புப் பயிற்சி மற்றும் சுய அறிமுகம் அமைக்கும் கருவி
- `site.css`, `site.js` — responsive வடிவமைப்பும் interaction-களும்
- build step / npm install தேவையில்லை; browser-ல் நேரடியாக static website ஆக இயங்கும்.

உங்கள் கணினியில் project folder-இல் terminal திறந்து:

```bash
python3 -m http.server 8000
```

பிறகு `http://localhost:8000` திறக்கவும். Audio file-களைத் தேடுவதற்காக local server வழியாகத் திறப்பது அவசியம்; `index.html`-ஐ file-ஆக நேரடியாக double-click செய்ய வேண்டாம்.

## Audio — Track 28–32 சேர்ப்பது

கொரிய audio file-களை இந்த folder-இல் வைக்கவும்:

```text
audio/chapter-01/
```

File name-கள் lowercase-ஆக, கீழே உள்ளபடி இருக்க வேண்டும்:

| File | பாடத்தில் வரும் பகுதி |
|---|---|
| `track28.mp3` | நாடு பற்றி உரையாடல் — அகுங் / மாது |
| `track29.mp3` | ㅏ · ㅓ · ㅗ உச்சரிப்பு |
| `track30.mp3` | தொழில் உரையாடல் — நிட்சனன் / கார்லோ |
| `track31.mp3` | `잘 부탁드립니다` பயனுள்ள சொற்றொடர் |
| `track32.mp3` | கேட்புப் பயிற்சி — கேள்விகள் 1–5 |

MP3 பரிந்துரைக்கப்படுகிறது. Website `.mp3`, `.m4a`, `.ogg`, `.wav`, `.aac` extension-களையும் தேடும்; உதாரணமாக `track28.wav` என்ற பெயரும் ஏற்றுக்கொள்ளப்படும். File-களைச் சேர்த்த பிறகு website-ஐ refresh செய்து, அந்த track card-இல் Play அழுத்தவும். கோப்பு கிடைக்கவில்லை என்றால் சரியான folder/name-ஐக் காட்டும் செய்தி வரும்.

Audio file-கள் இந்த repository-ல் சேர்க்கப்படவில்லை. உங்களிடம் பயன்படுத்த அனுமதி உள்ள track-களை மட்டும் வைக்கவும். ஒவ்வொரு track-க்கான வழிமுறைகள் `audio/chapter-01/README.md`-லுமுள்ளன.

## PowerPoint deck

- `slides/EPS_TOPIK_Chapter_01_Self_Introduction.pptx` — 22-slide, 16:9 editable presentation
- `scripts/build_chapter01_deck.py` — deck உருவாக்கும் Python script
- `assets/chapter01/` — பாடத்திற்குப் பயன்படுத்தப்படும் visual assets

Deck-ஐ மீண்டும் உருவாக்க:

```bash
python -m pip install -r requirements.txt
python scripts/build_chapter01_deck.py
```
