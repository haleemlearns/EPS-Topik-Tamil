# EPS-Topik-Tamil

தமிழ் பேசும் கற்றவர்களுக்கான EPS-TOPIK கொரிய மொழிக் கற்றல் திட்டம். முதன்மைப் பக்கம் திட்டத்தை அறிமுகப்படுத்துகிறது; பாடம் 01 தனிப் பக்கத்தில் உள்ளது. 60 அத்தியாயக் கற்றல் பாதை படிப்படியாக விரிவுபடுத்தப்படுவதற்காக அமைக்கப்பட்டுள்ளது.

## Website — தளத்தை இயக்குவது

- `index.html` — landing page: About Us, Mission, Vision, 60-அத்தியாய roadmap, பாடம் 01 மற்றும் தொடர்பு வழி
- `chapters/chapter-01.html` — தமிழ் வழி Chapter 01 பாடம், பயிற்சிகள் மற்றும் audio players
- `landing.css`, `landing.js` — landing page வடிவமைப்பும் chapter roadmap-மும்
- `site.css`, `site.js` — பாடப் பக்க வடிவமைப்பு, quiz-கள், சுய அறிமுகக் கருவி, audio player-கள்

Build step / npm install தேவையில்லை. Audio file-களைத் தேடுவதற்கு local HTTP server வழியாகத் திறக்கவும்:

```bash
python3 -m http.server 8000
```

பிறகு `http://localhost:8000` திறக்கவும். `index.html`-ஐ file-ஆக நேரடியாக double-click செய்ய வேண்டாம்; அப்படித் திறந்தால் browser audio file-களைத் தேட அனுமதிக்காமல் இருக்கலாம்.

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

MP3 பரிந்துரைக்கப்படுகிறது. Website `.mp3`, `.m4a`, `.ogg`, `.wav`, `.aac` extension-களையும் தேடும்; உதாரணமாக `track28.wav` என்ற பெயரும் ஏற்றுக்கொள்ளப்படும். File-களைச் சேர்த்த பிறகு பாடப் பக்கத்தை refresh செய்து, அதற்குரிய player-இல் Play அழுத்தவும். ஒவ்வொரு track-க்கும் எந்தப் பகுதியில் இயக்க வேண்டும் என்பதையும் `audio/chapter-01/README.md` விளக்குகிறது.

## PowerPoint deck

- `slides/EPS_TOPIK_Chapter_01_Self_Introduction.pptx` — 22-slide, 16:9 editable presentation
- `scripts/build_chapter01_deck.py` — deck உருவாக்கும் Python script
- `assets/chapter01/` — பாடம் மற்றும் website-ல் பயன்படுத்தப்படும் visual assets

Deck-ஐ மீண்டும் உருவாக்க:

```bash
python -m pip install -r requirements.txt
python scripts/build_chapter01_deck.py
```

## தொடர்பு

தற்போதைய Contact Us பொத்தான் project-இன் GitHub Issues பக்கத்திற்குச் செல்கிறது. மின்னஞ்சல் முகவரி அல்லது பிற தொடர்பு விவரங்கள் வழங்கப்பட்டால் பின்னர் சேர்க்கலாம்.
