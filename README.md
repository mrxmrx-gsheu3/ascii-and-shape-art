<div align="center">
  <img src="assets/banner.jpg" alt="ASCII & Shape Art Banner" width="100%" />
  <br />
  <img src="assets/logo.jpg" alt="ASCII & Shape Art Logo" width="110" />
  <h1>ascii-and-shape-art</h1>
  <p><strong>مهارة متكاملة لفن الـ ASCII في التيرمنال، رسومات Python Turtle، وتحويل الصور إلى نصوص وواجهات ويب متجاوبة.</strong></p>
</div>

## المميزات
- **رسومات تيرمنال 2D/3D** (`scripts/terminal_shapes.py`): كوكب بحلقات (Accretion)، عين متفاعلة، ودوامة رياضية.
- **متجاوبة مع حجم الشاشة**: تتكيّف تلقائياً مع عرض وارتفاع التيرمنال (`shutil.get_terminal_size()`).
- **ثابت أو متحرك + ملوّن أو أبيض وأسود**: اختر بين `--mode static|animate` و`--theme crimson|gold|cyan|mono`.
- **رسومات Python Turtle** (`scripts/turtle_shapes.py`): زهرة دوار الشمس (`137.5°`) ودوامة سداسية قزحية (`59°`).
- **محوّل صور إلى ASCII** (`scripts/img_to_ascii.py` + `web/index.html`): يعمل من سطر الأوامر أو من المتصفح بملف HTML واحد داكن بلمسة حمراء قرمزية.
- **جاهز لكل وكلاء الذكاء الاصطناعي**: ملف `SKILL.md` متوافق مع Claude Code وGemini CLI وCursor وCodex وOllama وTermux.

## التشغيل السريع
```bash
# تثبيت المهارة في Claude Code
mkdir -p ~/.claude/skills/ascii-and-shape-art
cp -r . ~/.claude/skills/ascii-and-shape-art/

# تجربة الأشكال في التيرمنال
python3 scripts/terminal_shapes.py --shape planet --mode static --theme crimson
python3 scripts/terminal_shapes.py --shape eye --mode animate --theme crimson
python3 scripts/terminal_shapes.py --shape spiral --mode static --mono
```

## واجهة الويب
افتح ملف `web/index.html` في أي متصفح لتحويل الصور إلى ASCII مع التحكم بالعرض والتباين واللون وزر نسخ/تحميل `.txt`.

## الرخصة
MIT © 2026 [mrxmrx-gsheu3](https://github.com/mrxmrx-gsheu3)
