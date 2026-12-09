from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
ASSET = ROOT / "assets" / "chapter01"
OUT = ROOT / "slides" / "EPS_TOPIK_Chapter_01_Self_Introduction.pptx"

SW, SH = 13.333333, 7.5
C = {
    "navy": "17263D",
    "ink": "243246",
    "muted": "687587",
    "cream": "F7F5F0",
    "white": "FFFFFF",
    "line": "E5E1D9",
    "pink": "D9657F",
    "pink_pale": "F9E8EC",
    "blue": "397DB7",
    "blue_pale": "E8F1F8",
    "orange": "E9853B",
    "orange_pale": "FBF0E4",
    "purple": "7656A5",
    "purple_pale": "F0EBF8",
    "teal": "1C9C94",
    "teal_pale": "E4F4F1",
    "green": "788C36",
    "green_pale": "EDF2E1",
    "gold": "E2B34A",
    "soft_gray": "F0EFEC",
}


def rgb(hex_color: str) -> RGBColor:
    return RGBColor.from_string(hex_color)


def set_bg(slide, color: str = C["cream"]):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(color)


def add_shape(slide, x, y, w, h, fill, *, line=None, radius=True, line_width=0.8):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill)
    if line:
        shape.line.color.rgb = rgb(line)
        shape.line.width = Pt(line_width)
    else:
        shape.line.fill.background()
    return shape


def add_line(slide, x1, y1, x2, y2, color=C["line"], width=1.0):
    shape = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    shape.line.color.rgb = rgb(color)
    shape.line.width = Pt(width)
    return shape


def add_text(
    slide,
    text,
    x,
    y,
    w,
    h,
    *,
    size=16,
    color=C["ink"],
    bold=False,
    font="Aptos",
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.MIDDLE,
    margin=0.02,
    italic=False,
):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(margin)
    tf.margin_right = Inches(margin)
    tf.margin_top = Inches(margin)
    tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = rgb(color)
    return box


def add_pill(slide, text, x, y, w, h, fill, *, color=C["white"], size=9.5):
    add_shape(slide, x, y, w, h, fill, radius=True)
    add_text(slide, text, x + 0.06, y + 0.01, w - 0.12, h - 0.02,
             size=size, color=color, bold=True, align=PP_ALIGN.CENTER, margin=0.01)


def add_image_contain(slide, path: Path, x, y, w, h):
    pic = slide.shapes.add_picture(str(path), Inches(x), Inches(y))
    ratio = pic.width / pic.height
    box_ratio = w / h
    if ratio >= box_ratio:
        new_w = Inches(w)
        new_h = int(new_w / ratio)
    else:
        new_h = Inches(h)
        new_w = int(new_h * ratio)
    pic.width, pic.height = new_w, new_h
    pic.left = Inches(x) + int((Inches(w) - new_w) / 2)
    pic.top = Inches(y) + int((Inches(h) - new_h) / 2)
    return pic


def add_image_crop(slide, path: Path, x, y, w, h):
    pic = slide.shapes.add_picture(str(path), Inches(x), Inches(y))
    ratio = pic.width / pic.height
    box_ratio = w / h
    if ratio > box_ratio:
        crop = (1 - box_ratio / ratio) / 2
        pic.crop_left = crop
        pic.crop_right = crop
    else:
        crop = (1 - ratio / box_ratio) / 2
        pic.crop_top = crop
        pic.crop_bottom = crop
    pic.left, pic.top = Inches(x), Inches(y)
    pic.width, pic.height = Inches(w), Inches(h)
    return pic


def add_photo_frame(slide, path: Path, x, y, w, h, *, frame=C["white"], crop=True):
    add_shape(slide, x - 0.055, y - 0.055, w + 0.11, h + 0.11, frame, line=C["line"], radius=True)
    if crop:
        return add_image_crop(slide, path, x, y, w, h)
    return add_image_contain(slide, path, x, y, w, h)


def standard_slide(prs, title, section, page, accent, subtitle=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_pill(slide, "EPS • TOPIK", 0.63, 0.28, 1.30, 0.30, C["navy"], size=8.8)
    add_text(slide, "CHAPTER 01   /   SELF INTRODUCTION", 2.06, 0.28, 3.5, 0.30,
             size=9.0, color=C["muted"], bold=True)
    add_pill(slide, section.upper(), 10.86, 0.28, 1.85, 0.30, accent, size=8.8)
    add_text(slide, title, 0.65, 0.68, 12.0, 0.55, size=27, color=C["navy"], bold=True)
    if subtitle:
        add_text(slide, subtitle, 0.68, 1.25, 12.0, 0.31, size=11.5, color=C["muted"])
    add_line(slide, 0.66, 7.04, 12.67, 7.04, C["line"], 0.75)
    add_text(slide, "EPS-TOPIK  •  BEGINNER KOREAN", 0.68, 7.10, 4.3, 0.20,
             size=8.2, color=C["muted"], bold=True)
    add_text(slide, f"{page:02d} / 22", 11.76, 7.10, 0.88, 0.20,
             size=8.4, color=accent, bold=True, align=PP_ALIGN.RIGHT)
    return slide


def add_vocab_card(slide, x, y, w, h, hangul, english, flag_path):
    add_shape(slide, x, y, w, h, C["white"], line=C["line"], radius=True, line_width=0.55)
    add_image_contain(slide, flag_path, x + 0.15, y + 0.26, 0.90, 0.62)
    add_text(slide, hangul, x + 1.15, y + 0.19, w - 1.28, 0.39,
             size=16, color=C["navy"], bold=True)
    add_text(slide, english, x + 1.16, y + 0.61, w - 1.30, 0.32,
             size=11.2, color=C["muted"])


def add_job_card(slide, x, y, hangul, english, image_path, accent):
    w, h = 2.86, 2.18
    add_shape(slide, x, y, w, h, C["white"], line=C["line"], radius=True, line_width=0.6)
    add_shape(slide, x + 0.15, y + 0.18, 0.07, h - 0.36, accent, radius=True)
    add_image_contain(slide, image_path, x + 0.26, y + 0.27, 1.05, 1.55)
    add_text(slide, hangul, x + 1.35, y + 0.54, 1.35, 0.46,
             size=15.5, color=C["navy"], bold=True)
    add_text(slide, english, x + 1.35, y + 1.03, 1.36, 0.72,
             size=11.0, color=C["muted"], valign=MSO_ANCHOR.TOP)


def new_presentation():
    prs = Presentation()
    prs.slide_width = Inches(SW)
    prs.slide_height = Inches(SH)
    prs.core_properties.title = "EPS-TOPIK Chapter 01 — Self Introduction"
    prs.core_properties.subject = "Beginner Korean: greetings, country, occupations and introductions"
    prs.core_properties.author = "EPS-TOPIK Tamil learning resource"
    prs.core_properties.keywords = "EPS-TOPIK, Korean, self introduction, Tamil learner support"
    return prs


def slide_01_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide, C["navy"])
    add_pill(slide, "EPS • TOPIK", 0.72, 0.62, 1.42, 0.34, C["pink"], size=9.2)
    add_text(slide, "BEGINNER KOREAN  /  CHAPTER 01", 0.75, 1.19, 4.9, 0.34,
             size=10, color="BDC8D5", bold=True)
    add_text(slide, "자기소개", 0.72, 1.75, 5.0, 0.65,
             size=34, color=C["white"], bold=True, font="Malgun Gothic")
    add_text(slide, "Self Introduction", 0.72, 2.45, 5.1, 0.77,
             size=35, color=C["white"], bold=True)
    add_text(slide, "Say who you are. Ask where people are from.\nShare what you do.",
             0.76, 3.35, 4.9, 0.83, size=17, color="DCE4EC", valign=MSO_ANCHOR.TOP)
    add_shape(slide, 0.75, 4.43, 4.75, 0.70, "243750", line="3B4B61", radius=True)
    add_text(slide, "NAME    •    COUNTRY    •    OCCUPATION", 0.96, 4.57, 4.34, 0.38,
             size=12.2, color="FFFFFF", bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, "சுய அறிமுகம்  ·  தமிழ் வழிக் கற்றல்", 0.77, 5.42, 4.85, 0.40,
             size=14, color="F0BAC6", font="Noto Sans Tamil")
    add_photo_frame(slide, ASSET / "photos" / "cover-scene.png", 6.02, 0.88, 6.63, 4.13)
    add_shape(slide, 6.03, 5.27, 6.63, 0.92, C["white"], radius=True)
    add_text(slide, "Make your first meeting feel easy.", 6.30, 5.39, 5.95, 0.32,
             size=17, color=C["navy"], bold=True)
    add_text(slide, "A practical EPS-TOPIK lesson • Korean + English glosses",
             6.31, 5.75, 5.93, 0.25, size=10.5, color=C["muted"])
    add_text(slide, "Based on the supplied EPS-TOPIK Chapter 1 notes, pp. 50–59.",
             0.77, 6.77, 5.5, 0.24, size=8.8, color="AAB7C5")


def slide_02_outcomes(prs):
    s = standard_slide(prs, "What you'll be able to do", "LEARNING GOALS", 2, C["pink"],
                       "Three practical targets for your first Korean conversation.")
    cards = [
        (0.68, C["pink"], "01", "Introduce yourself", "안녕하세요? 저는 ___입니다.", "Hello. I'm ___."),
        (4.77, C["blue"], "02", "Talk about country", "어느 나라 사람입니까?", "Ask and answer where someone is from."),
        (8.86, C["teal"], "03", "Talk about work", "___ 씨는 학생입니까?", "Ask and answer about an occupation."),
    ]
    for x, accent, number, title, korean, english in cards:
        add_shape(s, x, 1.88, 3.79, 3.83, C["white"], line=C["line"], radius=True)
        add_shape(s, x + 0.24, 2.15, 0.55, 0.55, accent, radius=True)
        add_text(s, number, x + 0.25, 2.17, 0.53, 0.49, size=14, color=C["white"], bold=True,
                 align=PP_ALIGN.CENTER)
        add_text(s, title, x + 0.26, 2.92, 3.26, 0.52, size=19, color=C["navy"], bold=True)
        add_text(s, korean, x + 0.27, 3.67, 3.24, 0.76, size=17, color=accent, bold=True,
                 font="Malgun Gothic", valign=MSO_ANCHOR.TOP)
        add_text(s, english, x + 0.27, 4.57, 3.20, 0.60, size=12.4, color=C["muted"],
                 valign=MSO_ANCHOR.TOP)
    add_shape(s, 0.68, 5.96, 11.97, 0.67, C["navy"], radius=True)
    add_text(s, "KEY FORMS", 0.93, 6.09, 1.28, 0.32, size=9.8, color="C6D0DB", bold=True)
    add_text(s, "N + 입니다  ·  N + 입니까?  ·  N + 은/는", 2.25, 6.05, 5.4, 0.39,
             size=16, color=C["white"], bold=True, font="Malgun Gothic")
    add_text(s, "Introduce  →  ask  →  answer", 8.18, 6.08, 4.05, 0.34,
             size=12, color="D9E0E8", align=PP_ALIGN.RIGHT)


def slide_03_intro_builder(prs):
    s = standard_slide(prs, "A simple self-introduction", "SPEAK", 3, C["pink"],
                       "Build a warm first impression with three short parts.")
    add_shape(s, 0.68, 1.83, 5.35, 4.90, C["white"], line=C["line"], radius=True)
    rows = [
        ("01", "안녕하세요?", "Hello? / Hello.", C["pink"]),
        ("02", "저는 [이름]입니다.", "I am [name].", C["blue"]),
        ("03", "[나라] 사람입니다.", "I am from [country].", C["teal"]),
    ]
    for i, (num, ko, en, accent) in enumerate(rows):
        yy = 2.08 + i * 1.29
        add_shape(s, 0.96, yy + 0.12, 0.48, 0.48, accent, radius=True)
        add_text(s, num, 0.98, yy + 0.13, 0.44, 0.44, size=10.5, color=C["white"], bold=True,
                 align=PP_ALIGN.CENTER)
        add_text(s, ko, 1.61, yy + 0.03, 4.05, 0.49, size=18, color=C["navy"], bold=True,
                 font="Malgun Gothic")
        add_text(s, en, 1.63, yy + 0.57, 4.03, 0.35, size=12.3, color=C["muted"])
    add_line(s, 0.97, 5.96, 5.69, 5.96, C["line"], 0.8)
    add_text(s, "Try it", 1.00, 6.08, 0.75, 0.28, size=10, color=C["pink"], bold=True)
    add_text(s, "저는 [이름]입니다.  +  [나라] 사람입니다.", 1.75, 6.04, 4.00, 0.38,
             size=12.5, color=C["navy"], bold=True, font="Malgun Gothic")
    add_photo_frame(s, ASSET / "photos" / "country-conversation.png", 6.36, 1.83, 6.28, 3.42)
    add_shape(s, 6.36, 5.48, 6.28, 1.25, C["pink_pale"], radius=True)
    add_pill(s, "SAMPLE", 6.62, 5.70, 0.91, 0.29, C["pink"], size=8.5)
    add_text(s, "저는 마두입니다. 네팔 사람입니다.", 7.72, 5.60, 4.50, 0.36,
             size=16, color=C["navy"], bold=True, font="Malgun Gothic")
    add_text(s, "I'm Madhu. I'm from Nepal.", 7.74, 6.03, 4.42, 0.33,
             size=12.3, color=C["muted"])


def slide_04_grammar_copula(prs):
    s = standard_slide(prs, "Turn a noun into a statement—or a question", "GRAMMAR", 4, C["orange"],
                       "In polite/formal speech, these endings follow a noun.")
    add_shape(s, 0.68, 1.86, 5.84, 4.46, C["white"], line=C["line"], radius=True)
    add_shape(s, 0.68, 1.86, 5.84, 0.13, C["teal"], radius=True)
    add_pill(s, "STATEMENT", 1.00, 2.18, 1.30, 0.32, C["teal"], size=9)
    add_text(s, "NOUN  +  입니다", 1.02, 2.78, 4.95, 0.62, size=24, color=C["navy"], bold=True,
             font="Malgun Gothic")
    add_text(s, "저는 아궁입니다.", 1.02, 3.62, 4.95, 0.46, size=19, color=C["teal"], bold=True,
             font="Malgun Gothic")
    add_text(s, "I am Agung.", 1.04, 4.13, 4.92, 0.30, size=12.5, color=C["muted"])
    add_text(s, "저는 네팔 사람입니다.", 1.02, 4.76, 4.95, 0.46, size=18, color=C["navy"], bold=True,
             font="Malgun Gothic")
    add_text(s, "I am from Nepal.", 1.04, 5.27, 4.92, 0.30, size=12.5, color=C["muted"])

    add_shape(s, 6.79, 1.86, 5.84, 4.46, C["white"], line=C["line"], radius=True)
    add_shape(s, 6.79, 1.86, 5.84, 0.13, C["orange"], radius=True)
    add_pill(s, "QUESTION", 7.11, 2.18, 1.23, 0.32, C["orange"], size=9)
    add_text(s, "NOUN  +  입니까?", 7.13, 2.78, 4.95, 0.62, size=24, color=C["navy"], bold=True,
             font="Malgun Gothic")
    add_text(s, "어느 나라 사람입니까?", 7.13, 3.62, 4.95, 0.46, size=19, color=C["orange"], bold=True,
             font="Malgun Gothic")
    add_text(s, "What country are you from?", 7.15, 4.13, 4.92, 0.30, size=12.5, color=C["muted"])
    add_text(s, "학생입니까?", 7.13, 4.76, 4.95, 0.46, size=18, color=C["navy"], bold=True,
             font="Malgun Gothic")
    add_text(s, "Are you a student?", 7.15, 5.27, 4.92, 0.30, size=12.5, color=C["muted"])
    add_shape(s, 0.68, 6.49, 11.95, 0.37, C["orange_pale"], radius=True)
    add_text(s, "Answer with 네 (yes) or 아니요 (no), then give the noun + 입니다.",
             0.91, 6.51, 11.50, 0.31, size=11.5, color=C["ink"], bold=True, align=PP_ALIGN.CENTER)


def slide_05_countries_a(prs):
    s = standard_slide(prs, "나라 이름 · Countries  1/2", "VOCABULARY", 5, C["blue"],
                       "Recognize these country names. Add 사람 to say ‘a person from …’.")
    data = [
        ("한국", "Republic of Korea", "korea"), ("네팔", "Nepal", "nepal"),
        ("동티모르", "East Timor", "east_timor"), ("라오스", "Laos", "laos"),
        ("몽골", "Mongolia", "mongolia"), ("미얀마", "Myanmar", "myanmar"),
        ("방글라데시", "Bangladesh", "bangladesh"), ("베트남", "Vietnam", "vietnam"),
        ("스리랑카", "Sri Lanka", "sri_lanka"),
    ]
    for i, (ko, en, slug) in enumerate(data):
        col, row = i % 3, i // 3
        x, y = 0.68 + col * 4.08, 1.80 + row * 1.39
        add_vocab_card(s, x, y, 3.87, 1.19, ko, en, ASSET / "flags" / f"{slug}.png")
    add_shape(s, 0.68, 6.14, 11.96, 0.58, C["blue_pale"], radius=True)
    add_text(s, "PATTERN", 0.92, 6.26, 0.92, 0.28, size=9.2, color=C["blue"], bold=True)
    add_text(s, "저는 네팔 사람입니다.  =  I am from Nepal.", 1.98, 6.20, 6.40, 0.35,
             size=15, color=C["navy"], bold=True, font="Malgun Gothic")
    add_text(s, "country + 사람", 9.23, 6.26, 2.96, 0.28, size=11, color=C["muted"], align=PP_ALIGN.RIGHT)


def slide_06_countries_b(prs):
    s = standard_slide(prs, "나라 이름 · Countries  2/2", "VOCABULARY", 6, C["blue"],
                       "The same pattern works with every country on this list.")
    data = [
        ("우즈베키스탄", "Uzbekistan", "uzbekistan"), ("인도네시아", "Indonesia", "indonesia"),
        ("중국", "China", "china"), ("캄보디아", "Cambodia", "cambodia"),
        ("키르기스스탄", "Kyrgyzstan", "kyrgyzstan"), ("타지키스탄", "Tajikistan", "tajikistan"),
        ("태국", "Thailand", "thailand"), ("파키스탄", "Pakistan", "pakistan"),
        ("필리핀", "The Philippines", "philippines"),
    ]
    for i, (ko, en, slug) in enumerate(data):
        col, row = i % 3, i // 3
        x, y = 0.68 + col * 4.08, 1.80 + row * 1.39
        add_vocab_card(s, x, y, 3.87, 1.19, ko, en, ASSET / "flags" / f"{slug}.png")
    add_shape(s, 0.68, 6.14, 11.96, 0.58, C["blue_pale"], radius=True)
    add_text(s, "USEFUL WORDS", 0.92, 6.26, 1.08, 0.28, size=9.0, color=C["blue"], bold=True)
    add_text(s, "어느 which   ·   사람 person   ·   이름 name   ·   국적 nationality   ·   누구 who",
             2.08, 6.20, 10.18, 0.35, size=11.2, color=C["navy"], bold=True,
             font="Malgun Gothic")


def slide_07_country_drill(prs):
    s = standard_slide(prs, "Practice: where are they from?", "SPEAK", 7, C["purple"],
                       "Take turns asking the question, then answer with the country + 사람.")
    add_shape(s, 0.68, 1.82, 11.97, 0.84, C["navy"], radius=True)
    add_pill(s, "ASK", 0.93, 2.08, 0.68, 0.31, C["purple"], size=8.5)
    add_text(s, "어느 나라 사람입니까?", 1.80, 1.97, 5.40, 0.45, size=21, color=C["white"], bold=True,
             font="Malgun Gothic")
    add_text(s, "What country are you from?", 7.50, 2.02, 4.62, 0.38,
             size=13.5, color="D9E0E8", align=PP_ALIGN.RIGHT)
    data = [("네팔", "Nepal", "nepal"), ("베트남", "Vietnam", "vietnam"), ("스리랑카", "Sri Lanka", "sri_lanka")]
    for i, (ko, en, slug) in enumerate(data):
        x = 0.68 + i * 4.08
        add_shape(s, x, 2.91, 3.87, 3.38, C["white"], line=C["line"], radius=True)
        add_image_contain(s, ASSET / "flags" / f"{slug}.png", x + 1.23, 3.18, 1.40, 0.90)
        add_text(s, ko, x + 0.25, 4.22, 3.36, 0.44, size=20, color=C["navy"], bold=True,
                 font="Malgun Gothic", align=PP_ALIGN.CENTER)
        add_text(s, en, x + 0.25, 4.66, 3.36, 0.29, size=11.5, color=C["muted"], align=PP_ALIGN.CENTER)
        add_line(s, x + 0.35, 5.12, x + 3.52, 5.12, C["line"], 0.8)
        add_text(s, "저는 ______ 사람입니다.", x + 0.22, 5.30, 3.43, 0.40,
                 size=14, color=C["purple"], bold=True, font="Malgun Gothic", align=PP_ALIGN.CENTER)
        add_text(s, "I'm from ______.", x + 0.26, 5.75, 3.35, 0.29,
                 size=11, color=C["muted"], align=PP_ALIGN.CENTER)
    add_text(s, "After each answer, switch roles and ask again.", 0.82, 6.51, 11.68, 0.30,
             size=11.5, color=C["purple"], bold=True, align=PP_ALIGN.CENTER)


def slide_08_jobs_a(prs):
    s = standard_slide(prs, "직업명 · Occupations  1/2", "VOCABULARY", 8, C["blue"],
                       "Point, say the Korean word, then make a sentence with 입니다.")
    data = [
        ("학생", "student", "student"), ("선생님", "teacher (honorific)", "teacher"),
        ("회사원", "company employee", "company_employee"), ("근로자", "worker", "worker"),
        ("경찰관", "police officer", "police_officer"), ("소방관", "firefighter", "firefighter"),
        ("공무원", "public official", "public_official"), ("점원", "clerk", "clerk"),
    ]
    for i, (ko, en, slug) in enumerate(data):
        col, row = i % 4, i // 4
        x, y = 0.68 + col * 3.07, 1.84 + row * 2.36
        add_job_card(s, x, y, ko, en, ASSET / "jobs" / f"{slug}.png", C["blue"])
    add_shape(s, 0.68, 6.63, 11.97, 0.25, C["blue_pale"], radius=True)
    add_text(s, "저는 학생입니다.  •  I am a student.", 0.90, 6.61, 11.55, 0.28,
             size=11.2, color=C["blue"], bold=True, font="Malgun Gothic", align=PP_ALIGN.CENTER)


def slide_09_jobs_b(prs):
    s = standard_slide(prs, "직업명 · Occupations  2/2", "VOCABULARY", 9, C["blue"],
                       "Keep the word order: topic/name + job + 입니다.")
    data = [
        ("의사", "doctor", "doctor"), ("간호사", "nurse", "nurse"),
        ("요리사", "cook", "cook"), ("운전기사", "driver", "driver"),
        ("기술자", "technician", "technician"), ("목수", "carpenter", "carpenter"),
        ("농부", "farmer", "farmer"), ("어부", "fisherperson", "fisher"),
    ]
    for i, (ko, en, slug) in enumerate(data):
        col, row = i % 4, i // 4
        x, y = 0.68 + col * 3.07, 1.84 + row * 2.36
        add_job_card(s, x, y, ko, en, ASSET / "jobs" / f"{slug}.png", C["blue"])
    add_shape(s, 0.68, 6.63, 11.97, 0.25, C["blue_pale"], radius=True)
    add_text(s, "씨 Mr./Ms.   ·   저 I   ·   아니요 no   ·   네 yes", 0.90, 6.61, 11.55, 0.28,
             size=11.2, color=C["blue"], bold=True, font="Malgun Gothic", align=PP_ALIGN.CENTER)


def slide_10_topic_particle(prs):
    s = standard_slide(prs, "은/는 marks the topic", "GRAMMAR", 10, C["orange"],
                       "It attaches to a noun and shows what the sentence is about.")
    add_shape(s, 0.68, 1.84, 3.20, 4.95, C["orange_pale"], radius=True)
    add_pill(s, "TOPIC MARKER", 0.98, 2.13, 1.35, 0.32, C["orange"], size=8.4)
    add_text(s, "은 / 는", 0.98, 2.75, 2.60, 0.70, size=31, color=C["navy"], bold=True,
             font="Malgun Gothic")
    add_text(s, "The noun before it\nbecomes the topic.", 1.00, 3.57, 2.54, 0.80,
             size=16, color=C["ink"], bold=True, valign=MSO_ANCHOR.TOP)
    add_line(s, 1.00, 4.61, 3.54, 4.61, "E6D6BF", 1.0)
    add_text(s, "저 + 는  →  저는", 1.00, 4.83, 2.54, 0.42, size=18, color=C["orange"],
             bold=True, font="Malgun Gothic")
    add_text(s, "Use 은 after a consonant; 는 after a vowel.", 1.00, 5.53, 2.54, 0.83,
             size=12.2, color=C["muted"], valign=MSO_ANCHOR.TOP)

    add_shape(s, 4.13, 1.84, 4.12, 1.82, C["white"], line=C["line"], radius=True)
    add_pill(s, "FINAL CONSONANT  ·  받침 O", 4.43, 2.10, 2.32, 0.30, C["orange"], size=8.1)
    add_text(s, "은", 4.48, 2.57, 0.78, 0.63, size=27, color=C["orange"], bold=True, font="Malgun Gothic")
    add_text(s, "투안 + 은  →  투안은", 5.25, 2.66, 2.63, 0.45, size=16, color=C["navy"], bold=True,
             font="Malgun Gothic")

    add_shape(s, 8.48, 1.84, 4.16, 1.82, C["white"], line=C["line"], radius=True)
    add_pill(s, "FINAL VOWEL  ·  받침 X", 8.78, 2.10, 2.17, 0.30, C["teal"], size=8.1)
    add_text(s, "는", 8.83, 2.57, 0.78, 0.63, size=27, color=C["teal"], bold=True, font="Malgun Gothic")
    add_text(s, "진수 씨 + 는  →  진수 씨는", 9.59, 2.66, 2.72, 0.45, size=15, color=C["navy"], bold=True,
             font="Malgun Gothic")

    add_shape(s, 4.13, 3.91, 8.51, 2.88, C["white"], line=C["line"], radius=True)
    examples = [
        ("투안은 목수입니다.", "Tuan is a carpenter."),
        ("진수 씨는 회사원입니다.", "Mr. Jinsu is a company employee."),
        ("자하라 씨는 파키스탄 사람입니다.", "Ms. Jahara is from Pakistan."),
    ]
    for i, (ko, en) in enumerate(examples):
        yy = 4.18 + i * 0.78
        add_text(s, ko, 4.48, yy, 4.05, 0.37, size=16, color=C["navy"], bold=True, font="Malgun Gothic")
        add_text(s, en, 8.56, yy + 0.01, 3.70, 0.34, size=11.8, color=C["muted"])
        if i < 2:
            add_line(s, 4.48, yy + 0.58, 12.25, yy + 0.58, C["line"], 0.65)


def slide_11_job_questions(prs):
    s = standard_slide(prs, "Ask and answer about occupations", "SPEAK", 11, C["purple"],
                       "Use the topic marker before the person you are asking about.")
    add_shape(s, 0.68, 1.85, 5.36, 4.90, C["navy"], radius=True)
    add_pill(s, "MODEL", 0.98, 2.15, 0.80, 0.31, C["purple"], size=8.4)
    add_text(s, "칼로 씨는 학생입니까?", 1.00, 2.83, 4.69, 0.54,
             size=20, color=C["white"], bold=True, font="Malgun Gothic")
    add_text(s, "Carlo, are you a student?", 1.02, 3.37, 4.65, 0.31,
             size=12.2, color="C7D0DA")
    add_line(s, 1.00, 3.92, 5.61, 3.92, "46566C", 0.8)
    add_text(s, "아니요. 저는 근로자입니다.", 1.00, 4.22, 4.69, 0.53,
             size=19, color="F5C4CE", bold=True, font="Malgun Gothic")
    add_text(s, "No. I am a worker.", 1.02, 4.78, 4.65, 0.30,
             size=12.2, color="C7D0DA")
    add_shape(s, 1.00, 5.45, 4.65, 0.81, "243750", line="3A4A60", radius=True)
    add_text(s, "네 = yes     •     아니요 = no", 1.21, 5.66, 4.25, 0.35,
             size=13.2, color=C["white"], bold=True, align=PP_ALIGN.CENTER)

    add_shape(s, 6.32, 1.85, 6.32, 4.90, C["white"], line=C["line"], radius=True)
    add_text(s, "Swap in a name + job", 6.65, 2.14, 5.65, 0.43,
             size=18, color=C["navy"], bold=True)
    add_text(s, "[Name] 씨는 [job]입니까?", 6.66, 2.66, 5.58, 0.40,
             size=16, color=C["purple"], bold=True, font="Malgun Gothic")
    add_text(s, "씨 is a polite title placed after a name.", 6.69, 3.03, 5.56, 0.23,
             size=10.1, color=C["muted"])
    pairs = [("이반", "목수", "carpenter"), ("수루", "간호사", "nurse"),
             ("아딧", "회사원", "company employee"), ("모니카", "선생님", "teacher")]
    for i, (name, ko, en) in enumerate(pairs):
        yy = 3.30 + i * 0.61
        add_text(s, f"{name}  ·  {ko}", 6.70, yy, 2.60, 0.35, size=15, color=C["navy"],
                 bold=True, font="Malgun Gothic")
        add_text(s, en, 9.42, yy + 0.01, 2.75, 0.32, size=11.6, color=C["muted"])
    add_text(s, "Yes: 네, [job]입니다.     No: 아니요, [job]입니다.", 6.68, 5.91, 5.60, 0.48,
             size=12.0, color=C["purple"], bold=True)


def add_dialogue_turn(slide, x, y, w, speaker, korean, english, accent, height=0.91):
    add_shape(slide, x, y, w, height, C["white"], line=C["line"], radius=True, line_width=0.55)
    add_pill(slide, speaker, x + 0.15, y + 0.16, 0.84, 0.28, accent, size=8.4)
    add_text(slide, korean, x + 1.14, y + 0.09, w - 1.36, 0.40,
             size=14.7, color=C["navy"], bold=True, font="Malgun Gothic")
    add_text(slide, english, x + 1.16, y + 0.51, w - 1.40, 0.28,
             size=10.7, color=C["muted"])


def slide_12_dialogue_country(prs):
    s = standard_slide(prs, "Conversation 1 · Where are you from?", "CONVERSATION", 12, C["purple"],
                       "Read once for meaning, then repeat the Korean lines with a partner.")
    add_photo_frame(s, ASSET / "photos" / "country-conversation.png", 0.68, 1.86, 4.55, 4.33)
    add_pill(s, "AGUNG  ↔  MADHU", 0.86, 6.39, 2.08, 0.30, C["purple"], size=8.5)
    turns = [
        ("AGUNG", "안녕하세요? 아궁입니다. 동티모르 사람입니다.", "Hello, I'm Agung. I'm from East Timor.", C["purple"]),
        ("MADHU", "안녕하세요? 마두입니다.", "Hello, I'm Madhu.", C["blue"]),
        ("AGUNG", "어느 나라 사람입니까?", "What country are you from?", C["purple"]),
        ("MADHU", "네팔 사람입니다.", "I'm from Nepal.", C["blue"]),
    ]
    for i, turn in enumerate(turns):
        add_dialogue_turn(s, 5.55, 1.84 + i * 1.10, 7.08, *turn, height=0.94)
    add_shape(s, 5.55, 6.34, 7.08, 0.43, C["purple_pale"], radius=True)
    add_text(s, "Check: Agung → East Timor     •     Madhu → Nepal", 5.77, 6.39, 6.65, 0.32,
             size=11.6, color=C["purple"], bold=True, align=PP_ALIGN.CENTER)


def slide_13_dialogue_job(prs):
    s = standard_slide(prs, "Conversation 2 · Name, country, job", "CONVERSATION", 13, C["purple"],
                       "Notice how the question checks Carlo’s occupation.")
    add_photo_frame(s, ASSET / "photos" / "job-conversation.png", 0.68, 1.86, 4.55, 4.33)
    add_pill(s, "NITCHANAN  ↔  CARLO", 0.86, 6.39, 2.30, 0.30, C["purple"], size=8.2)
    turns = [
        ("NITCHANAN", "안녕하세요? 저는 닛차난입니다. 태국 사람입니다.", "Hello, I'm Nitchanan. I'm from Thailand.", C["purple"]),
        ("CARLO", "안녕하세요? 저는 칼로입니다. 필리핀 사람입니다.", "Hello, I'm Carlo. I'm from the Philippines.", C["blue"]),
        ("NITCHANAN", "칼로 씨는 학생입니까?", "Carlo, are you a student?", C["purple"]),
        ("CARLO", "아니요. 저는 근로자입니다.", "No. I'm a worker.", C["blue"]),
    ]
    for i, turn in enumerate(turns):
        add_dialogue_turn(s, 5.55, 1.84 + i * 1.10, 7.08, *turn, height=0.94)
    add_shape(s, 5.55, 6.34, 7.08, 0.43, C["purple_pale"], radius=True)
    add_text(s, "Ask your partner: Where is Nitchanan from?  Is Carlo a student?", 5.73, 6.39, 6.73, 0.32,
             size=10.8, color=C["purple"], bold=True, align=PP_ALIGN.CENTER)


def slide_14_pronunciation(prs):
    s = standard_slide(prs, "Pronunciation lab · ㅏ / ㅓ / ㅗ", "PRONUNCIATION", 14, C["purple"],
                       "Compare the mouth opening and the lip shape; keep each vowel clear.")
    data = [
        ("ㅏ", "아", "a (approx.)", "Open the mouth wide", "아기", "baby", C["pink"]),
        ("ㅓ", "어", "eo (approx.)", "Slightly less open than ㅏ", "어제", "yesterday", C["blue"]),
        ("ㅗ", "오", "o (approx.)", "Less open; round the lips forward", "오리", "duck", C["teal"]),
    ]
    for i, (vowel, syllable, roman, cue, word, gloss, accent) in enumerate(data):
        x = 0.68 + i * 4.08
        add_shape(s, x, 1.90, 3.87, 4.58, C["white"], line=C["line"], radius=True)
        add_shape(s, x + 1.25, 2.19, 1.37, 1.10, accent, radius=True)
        add_text(s, vowel, x + 1.30, 2.23, 1.27, 0.95, size=36, color=C["white"], bold=True,
                 font="Malgun Gothic", align=PP_ALIGN.CENTER)
        add_text(s, f"{syllable}  ·  {roman}", x + 0.31, 3.56, 3.25, 0.39,
                 size=16, color=C["navy"], bold=True, font="Malgun Gothic", align=PP_ALIGN.CENTER)
        add_text(s, cue, x + 0.40, 4.11, 3.07, 0.75, size=12.3, color=C["muted"],
                 align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.TOP)
        add_line(s, x + 0.42, 5.02, x + 3.45, 5.02, C["line"], 0.8)
        add_text(s, word, x + 0.35, 5.18, 3.18, 0.40, size=17, color=accent, bold=True,
                 font="Malgun Gothic", align=PP_ALIGN.CENTER)
        add_text(s, gloss, x + 0.37, 5.60, 3.14, 0.30, size=11.5, color=C["muted"], align=PP_ALIGN.CENTER)
    add_shape(s, 0.68, 6.63, 11.97, 0.25, C["purple_pale"], radius=True)
    add_text(s, "Listen → repeat → contrast: 아  ·  어  ·  오", 0.90, 6.61, 11.55, 0.28,
             size=11.2, color=C["purple"], bold=True, font="Malgun Gothic", align=PP_ALIGN.CENTER)


def slide_15_useful_phrase(prs):
    s = standard_slide(prs, "One phrase for a courteous first meeting", "USEFUL EXPRESSION", 15, C["teal"],
                       "A natural Korean expression with no exact one-line English equivalent.")
    add_shape(s, 0.68, 1.87, 4.48, 4.86, C["teal_pale"], radius=True)
    add_pill(s, "REMEMBER THIS", 0.99, 2.18, 1.47, 0.32, C["teal"], size=8.7)
    add_text(s, "잘\n부탁드립니다.", 1.00, 2.86, 3.80, 1.52, size=31, color=C["navy"], bold=True,
             font="Malgun Gothic", valign=MSO_ANCHOR.TOP)
    add_text(s, "A courteous phrase used when meeting someone for the first time.",
             1.01, 4.64, 3.75, 0.85, size=14, color=C["ink"], valign=MSO_ANCHOR.TOP)
    add_text(s, "Often: ‘I look forward to working with you’ / ‘I hope we get along.’",
             1.01, 5.64, 3.78, 0.77, size=11.5, color=C["muted"], valign=MSO_ANCHOR.TOP)

    add_shape(s, 5.47, 1.87, 7.18, 3.42, C["white"], line=C["line"], radius=True)
    add_dialogue_turn(s, 5.83, 2.28, 6.47, "A", "안녕하세요? 처음 뵙겠습니다.", "Hello. A pleasure to meet you.", C["blue"], 0.92)
    add_dialogue_turn(s, 5.83, 3.44, 6.47, "B", "안녕하세요? 잘 부탁드립니다.", "Hello. I look forward to working with you.", C["teal"], 0.92)
    add_shape(s, 5.47, 5.55, 7.18, 1.18, C["navy"], radius=True)
    add_text(s, "Literal sense", 5.79, 5.77, 1.43, 0.31, size=10, color="B8C4D1", bold=True)
    add_text(s, "“I ask for your favor” — use it as a warm, respectful closing to an introduction.",
             7.10, 5.68, 5.20, 0.66, size=12.3, color=C["white"], bold=True)


def slide_16_greeting_culture(prs):
    s = standard_slide(prs, "Korean greetings change with the relationship", "CULTURE", 16, C["teal"],
                       "Choose the greeting and gesture to match the person and situation.")
    cards = [
        ("bow-greeting.png", "Older / higher status", "안녕하세요?  ·  안녕하십니까?", "Bow to show respect."),
        ("friendly-wave.png", "Younger / close friend", "안녕?", "Wave lightly or raise a hand."),
        ("formal-handshake.png", "Formal situation", "Handshake", "A common formal greeting."),
        ("formal-handshake.png", "Much older / senior", "Handshake + support", "Place your left hand under your right forearm."),
    ]
    for i, (image, title, phrase, note) in enumerate(cards):
        col, row = i % 2, i // 2
        x, y = 0.68 + col * 6.12, 1.82 + row * 2.38
        add_shape(s, x, y, 5.86, 2.17, C["white"], line=C["line"], radius=True)
        add_image_crop(s, ASSET / "culture" / image, x + 0.18, y + 0.18, 1.80, 1.80)
        add_text(s, title, x + 2.20, y + 0.25, 3.35, 0.38, size=15.5, color=C["navy"], bold=True)
        add_text(s, phrase, x + 2.20, y + 0.73, 3.36, 0.43, size=13.2, color=C["teal"], bold=True,
                 font="Malgun Gothic")
        add_text(s, note, x + 2.20, y + 1.23, 3.33, 0.62, size=11.6, color=C["muted"],
                 valign=MSO_ANCHOR.TOP)
    add_shape(s, 0.68, 6.70, 11.97, 0.18, C["teal_pale"], radius=True)
    add_text(s, "안녕하세요? · 안녕하십니까? · 안녕? can be used at any time of day.",
             0.90, 6.61, 11.55, 0.30, size=10.8, color=C["teal"], bold=True,
             font="Malgun Gothic", align=PP_ALIGN.CENTER)


def slide_17_reading_vocabulary(prs):
    s = standard_slide(prs, "Reading check · Understand the labels", "READING", 17, C["pink"],
                       "Choose the word that belongs in each category.")
    data = [
        ("1", "나라", "country", ["네팔  ·  Nepal", "남자  ·  male", "30세  ·  age 30", "회사원  ·  company employee"]),
        ("2", "직업", "occupation", ["여자  ·  female", "25세  ·  age 25", "농부  ·  farmer", "대구시  ·  Daegu city"]),
        ("3", "국적", "nationality", ["어부  ·  fisherperson", "남자  ·  male", "베트남  ·  Vietnam", "부산시  ·  Busan city"]),
    ]
    for i, (number, category, gloss, choices) in enumerate(data):
        x = 0.68 + i * 4.08
        add_shape(s, x, 1.88, 3.87, 4.43, C["white"], line=C["line"], radius=True)
        add_pill(s, number, x + 0.25, 2.13, 0.47, 0.31, C["pink"], size=8.5)
        add_text(s, category, x + 0.28, 2.68, 3.24, 0.48, size=25, color=C["navy"], bold=True,
                 font="Malgun Gothic")
        add_text(s, gloss, x + 0.30, 3.16, 3.22, 0.30, size=12, color=C["muted"])
        for j, option in enumerate(choices):
            yy = 3.63 + j * 0.55
            add_shape(s, x + 0.25, yy, 3.37, 0.42, C["cream"], radius=True)
            add_text(s, option, x + 0.39, yy + 0.04, 3.10, 0.34, size=11.8, color=C["ink"],
                     bold=False, font="Malgun Gothic")
    add_shape(s, 0.68, 6.48, 11.97, 0.32, C["pink_pale"], radius=True)
    add_text(s, "Think by category: country  ·  occupation  ·  nationality", 0.90, 6.48, 11.55, 0.30,
             size=10.6, color=C["pink"], bold=True, align=PP_ALIGN.CENTER)


def slide_17_reading_card(prs):
    s = standard_slide(prs, "Reading check · Read the profile card", "READING", 18, C["pink"],
                       "Scan the key fields first: name, nationality, status and issue date.")
    add_shape(s, 0.68, 1.84, 5.15, 4.95, C["white"], line=C["line"], radius=True)
    add_image_contain(s, ASSET / "reading" / "alien-card.png", 0.94, 2.06, 4.62, 3.52)
    add_text(s, "KEY FIELDS", 0.97, 5.78, 1.30, 0.28, size=9.5, color=C["pink"], bold=True)
    add_text(s, "후엔 · Vietnam · E-9 · issued 2024.05.10", 2.17, 5.73, 3.34, 0.41,
             size=11.1, color=C["navy"], bold=True, font="Malgun Gothic")
    add_text(s, "Choose the statement supported by the card.", 6.21, 1.94, 6.00, 0.49,
             size=17, color=C["navy"], bold=True)
    choices = [
        "①  She is from Vietnam.",
        "②  Her birthday is May 10.",
        "③  She received the card in July.",
        "④  She works at the Seoul Immigration Office.",
    ]
    for i, choice in enumerate(choices):
        yy = 2.74 + i * 0.83
        add_shape(s, 6.20, yy, 5.98, 0.64, C["white"], line=C["line"], radius=True, line_width=0.55)
        add_text(s, choice, 6.47, yy + 0.08, 5.45, 0.46, size=14.0, color=C["ink"],
                 bold=(i == 0))
    add_shape(s, 6.20, 6.16, 5.98, 0.50, C["pink_pale"], radius=True)
    add_text(s, "Look carefully: 990707 is not the issue date.", 6.39, 6.23, 5.60, 0.33,
             size=11.4, color=C["pink"], bold=True, align=PP_ALIGN.CENTER)


def slide_18_reading_culture(prs):
    s = standard_slide(prs, "Reading check · Find the true statement", "READING", 18, C["pink"],
                       "Read the Korean passage, then use the meaning—not a single keyword—to decide.")
    add_shape(s, 0.68, 1.84, 6.22, 4.98, C["white"], line=C["line"], radius=True)
    add_pill(s, "PASSAGE", 0.97, 2.09, 0.89, 0.30, C["pink"], size=8.5)
    korean = (
        "한국 사람들은 자신보다 나이가 많거나 지위가 높은 사람에게 인사할 때 허리를 굽혀 인사합니다. "
        "자신보다 어리거나 친한 사람에게는 손을 흔들어 인사합니다. 공적인 상황에서는 주로 악수를 하며 인사합니다. "
        "이때 자신보다 나이가 훨씬 많거나 지위가 높은 사람이라면 왼손으로 오른팔을 받치고 악수해야 합니다."
    )
    add_text(s, korean, 0.99, 2.56, 5.58, 1.81, size=14.2, color=C["navy"],
             font="Malgun Gothic", valign=MSO_ANCHOR.TOP)
    add_line(s, 0.99, 4.54, 6.56, 4.54, C["line"], 0.8)
    english = (
        "Bow to someone older or higher in status. Wave to someone younger or close. "
        "In formal settings, people usually shake hands. With a much older or senior person, "
        "support your right arm with your left hand."
    )
    add_text(s, english, 1.00, 4.74, 5.54, 1.42, size=12.0, color=C["muted"], valign=MSO_ANCHOR.TOP)

    add_shape(s, 7.20, 1.84, 5.44, 4.98, C["pink_pale"], radius=True)
    add_text(s, "Which statement is true?", 7.52, 2.15, 4.78, 0.46,
             size=17, color=C["navy"], bold=True)
    choices = [
        "①  Bow to a close friend.",
        "②  Wave in formal situations.",
        "③  Never shake hands with an older person.",
        "④  Support your right arm when shaking hands with a senior.",
    ]
    for i, choice in enumerate(choices):
        yy = 2.93 + i * 0.82
        add_shape(s, 7.50, yy, 4.82, 0.62, C["white"], line="EAD9DD", radius=True, line_width=0.55)
        add_text(s, choice, 7.73, yy + 0.08, 4.36, 0.46, size=12.2, color=C["ink"], bold=(i == 3))
    add_text(s, "Answer key on slide 20", 7.53, 6.34, 4.78, 0.29,
             size=10.4, color=C["pink"], bold=True, align=PP_ALIGN.RIGHT)


def slide_19_listening_quiz(prs):
    s = standard_slide(prs, "Listening check · Choose the best fit", "LISTENING", 19, C["green"],
                       "Work in pairs: one person reads the prompts aloud; the other listens and answers.")
    left_x, right_x = 0.68, 6.79
    # Question 1
    add_shape(s, left_x, 1.82, 5.82, 1.04, C["white"], line=C["line"], radius=True)
    add_pill(s, "1", 0.93, 2.04, 0.43, 0.31, C["green"], size=8.5)
    add_text(s, "Complete the country:  ___국", 1.53, 1.91, 4.60, 0.35,
             size=14, color=C["navy"], bold=True, font="Malgun Gothic")
    add_text(s, "태   /   미   /   수   /   조", 1.54, 2.34, 4.55, 0.30,
             size=11.4, color=C["muted"], font="Malgun Gothic")
    # Question 2
    add_shape(s, left_x, 3.00, 5.82, 1.68, C["white"], line=C["line"], radius=True)
    add_pill(s, "2", 0.93, 3.19, 0.43, 0.31, C["green"], size=8.5)
    add_text(s, "Best reply to “회사원입니까?”", 1.53, 3.08, 4.65, 0.35,
             size=13.1, color=C["navy"], bold=True, font="Malgun Gothic")
    add_text(s, "① 네, 회사원입니다.\n② 네, 회사원이 있습니다.\n③ 아니요, 회사원이 많습니다.\n④ 아니요, 회사원이 좋습니다.",
             1.54, 3.51, 4.62, 1.04, size=10.8, color=C["muted"],
             font="Malgun Gothic", valign=MSO_ANCHOR.TOP)
    # Question 3
    add_shape(s, left_x, 4.82, 5.82, 1.68, C["white"], line=C["line"], radius=True)
    add_pill(s, "3", 0.93, 5.02, 0.43, 0.31, C["green"], size=8.5)
    add_text(s, "Best reply to “어느 나라 사람입니까?”", 1.53, 4.91, 4.67, 0.35,
             size=12.6, color=C["navy"], bold=True, font="Malgun Gothic")
    add_text(s, "① 남자입니다.   ② 기술자입니다.\n③ 서른 살입니다.   ④ 네팔 사람입니다.",
             1.54, 5.37, 4.60, 0.82, size=10.9, color=C["muted"],
             font="Malgun Gothic", valign=MSO_ANCHOR.TOP)
    # Question 4
    add_shape(s, right_x, 1.82, 5.86, 2.20, C["white"], line=C["line"], radius=True)
    add_pill(s, "4", 7.05, 2.04, 0.43, 0.31, C["green"], size=8.5)
    add_text(s, "Two speakers say where they are from. What is the topic?", 7.66, 1.96, 4.57, 0.68,
             size=13.2, color=C["navy"], bold=True, valign=MSO_ANCHOR.TOP)
    add_text(s, "① name      ② age\n③ nationality      ④ gender", 7.66, 2.85, 4.50, 0.76,
             size=11.8, color=C["muted"], valign=MSO_ANCHOR.TOP)
    # Question 5
    add_shape(s, right_x, 4.18, 5.86, 2.32, C["white"], line=C["line"], radius=True)
    add_pill(s, "5", 7.05, 4.40, 0.43, 0.31, C["green"], size=8.5)
    add_text(s, "Listen to the correction. What are they talking about?", 7.66, 4.32, 4.57, 0.69,
             size=13.1, color=C["navy"], bold=True, valign=MSO_ANCHOR.TOP)
    add_text(s, "① hometown      ② occupation\n③ name             ④ nationality", 7.66, 5.22, 4.50, 0.76,
             size=11.8, color=C["muted"], valign=MSO_ANCHOR.TOP)
    add_shape(s, 6.79, 6.63, 5.86, 0.25, C["green_pale"], radius=True)
    add_text(s, "Read-aloud script + answers → slide 20", 6.98, 6.61, 5.48, 0.28,
             size=10.3, color=C["green"], bold=True, align=PP_ALIGN.CENTER)


def slide_20_keys_and_script(prs):
    s = standard_slide(prs, "Answer key + listening script", "REVIEW", 21, C["green"],
                       "Use the key after the learner has completed the reading and listening checks.")
    add_shape(s, 0.68, 1.84, 5.82, 2.18, C["white"], line=C["line"], radius=True)
    add_pill(s, "READING  ·  p.58", 0.97, 2.09, 1.46, 0.30, C["pink"], size=8.4)
    add_text(s, "1  ① Nepal     2  ③ farmer     3  ③ Vietnam", 1.00, 2.66, 5.15, 0.42,
             size=14, color=C["navy"], bold=True)
    add_text(s, "4  ① Vietnamese     5  ④ left hand supports right arm", 1.00, 3.25, 5.15, 0.51,
             size=12.0, color=C["muted"], bold=True)

    add_shape(s, 6.79, 1.84, 5.86, 2.18, C["white"], line=C["line"], radius=True)
    add_pill(s, "LISTENING  ·  p.59", 7.08, 2.09, 1.58, 0.30, C["green"], size=8.4)
    add_text(s, "1  태     2  ①     3  ④", 7.11, 2.66, 5.12, 0.42,
             size=15, color=C["navy"], bold=True, font="Malgun Gothic")
    add_text(s, "4  ③ nationality     5  ② occupation", 7.11, 3.25, 5.12, 0.44,
             size=12.3, color=C["muted"], bold=True)

    add_shape(s, 0.68, 4.24, 11.97, 2.59, C["navy"], radius=True)
    add_pill(s, "READ ALOUD", 0.98, 4.50, 1.28, 0.31, C["green"], size=8.3)
    script = [
        "1  남: 태국.",
        "2  여: 회사원입니까?",
        "3  여: 어느 나라 사람입니까?",
        "4  여: 안녕하세요? 저는 네팔 사람입니다.  /  남: 안녕하세요? 저는 몽골 사람입니다.",
        "5  남: 어부입니까?  /  여: 아니요. 저는 농부입니다.",
    ]
    for i, line in enumerate(script):
        add_text(s, line, 1.00, 4.96 + i * 0.34, 11.35, 0.29,
                 size=11.4 if i != 3 else 10.7, color=C["white"],
                 bold=(i in (0, 4)), font="Malgun Gothic")


def slide_21_roleplay(prs):
    s = standard_slide(prs, "Your 30-second introduction", "SPEAK", 21, C["pink"],
                       "Use the chapter forms, then finish with a courteous expression.")
    add_shape(s, 0.68, 1.84, 7.20, 4.91, C["white"], line=C["line"], radius=True)
    add_pill(s, "MAKE IT YOURS", 0.98, 2.13, 1.47, 0.31, C["pink"], size=8.4)
    lines = [
        ("안녕하세요?", "Hello."),
        ("저는 [이름]입니다.", "I am [name]."),
        ("저는 [나라] 사람입니다.", "I am from [country]."),
        ("저는 [직업]입니다.", "I am a [job]."),
        ("잘 부탁드립니다.", "I look forward to working with you."),
    ]
    for i, (ko, en) in enumerate(lines):
        yy = 2.66 + i * 0.69
        add_text(s, ko, 1.02, yy, 3.85, 0.38, size=16.3, color=C["navy"], bold=True,
                 font="Malgun Gothic")
        add_text(s, en, 4.92, yy + 0.02, 2.52, 0.35, size=11.4, color=C["muted"])
    add_shape(s, 8.19, 1.84, 4.46, 4.91, C["pink_pale"], radius=True)
    add_text(s, "SELF-CHECK", 8.50, 2.14, 2.02, 0.31, size=10, color=C["pink"], bold=True)
    checks = [
        "I can introduce myself.",
        "I can ask and answer about country.",
        "I can ask and answer about occupation.",
    ]
    for i, item in enumerate(checks):
        yy = 2.70 + i * 0.67
        add_shape(s, 8.51, yy + 0.05, 0.23, 0.23, C["white"], line=C["pink"], radius=False, line_width=1)
        add_text(s, item, 8.88, yy, 3.39, 0.42, size=11.8, color=C["ink"], bold=True)
    add_line(s, 8.50, 4.91, 12.30, 4.91, "E8CAD1", 0.8)
    add_text(s, "EXIT TICKET", 8.50, 5.16, 1.35, 0.30, size=9.4, color=C["pink"], bold=True)
    add_text(s, "Write one sentence with 은/는 + 입니다.", 8.50, 5.53, 3.72, 0.68,
             size=12.0, color=C["navy"], bold=True, valign=MSO_ANCHOR.TOP)
    add_text(s, "Source: supplied EPS-TOPIK Chapter 01 notes (pp. 50–59). Vocabulary, dialogues, grammar, etiquette and review activities adapted for instruction.",
             0.71, 6.80, 11.95, 0.20, size=8.0, color=C["muted"], italic=True)


def build():
    prs = new_presentation()
    slide_01_cover(prs)
    slide_02_outcomes(prs)
    slide_03_intro_builder(prs)
    slide_04_grammar_copula(prs)
    slide_05_countries_a(prs)
    slide_06_countries_b(prs)
    slide_07_country_drill(prs)
    slide_08_jobs_a(prs)
    slide_09_jobs_b(prs)
    slide_10_topic_particle(prs)
    slide_11_job_questions(prs)
    slide_12_dialogue_country(prs)
    slide_13_dialogue_job(prs)
    slide_14_pronunciation(prs)
    slide_15_useful_phrase(prs)
    slide_16_greeting_culture(prs)
    slide_17_reading_vocabulary(prs)
    slide_17_reading_card(prs)
    slide_18_reading_culture(prs)
    slide_19_listening_quiz(prs)
    slide_20_keys_and_script(prs)
    slide_21_roleplay(prs)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUT)
    print(f"Wrote {OUT} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
