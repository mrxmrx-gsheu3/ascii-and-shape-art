---
name: ascii-and-shape-art
description: مهارة متخصصة في رسم وتصميم الأشكال الهندسية، فن الـ ASCII في التيرمنال (ANSI Truecolor و2D/3D)، رسومات Python Turtle التفاعلية، وتحويل الصور إلى نصوص أو واجهات ويب. تُستخدم عندما يطلب المستخدم: "ارسم شكل"، "سوي ASCII art"، "ارسم في بايثون"، "صمم شعار تيرمنال"، "دوامة ألوان"، "كوكب أو عين في التيرمنال"، أو "موقع تحويل صورة إلى ASCII".
version: 1.0.0
author: mrxmrx-gsheu3
tags:
  - ascii-art
  - terminal-art
  - python-turtle
  - ansi-truecolor
  - creative-coding
  - generative-art
  - termux
  - image-to-ascii
  - web-app
---

# ASCII & Shape Art Studio

مهارة متكاملة لتصميم وتنفيذ الرسوم الهندسية وفن التيرمنال (ASCII / ANSI Truecolor) ورسومات Python Turtle وأدوات تحويل الصور إلى نصوص (CLI وWeb)، مع توافق كامل مع **Claude Code** و**Gemini CLI** و**Cursor** و**Codex** و**Ollama** و**Termux**.

## المبادئ الأساسية (Core Rules)
1. **التجاوب التلقائي مع حجم الشاشة**: استخدم دائماً `shutil.get_terminal_size((80, 24))` في التيرمنال، و`max-width: 100%` + `viewport` في الويب بحيث يظهر الشكل متناسقاً على الجوال والكمبيوتر.
2. **ثابت أو متحرك + ملوّن أو بدون لون**: وفّر خيارات `--mode static|animate` و`--color` / `--mono` و`--theme crimson|gold|cyan|mono`.
3. **بدون اعتماديات إجبارية في التيرمنال**: اجعل سكربتات التيرمنال تعمل بـ Python القياسي (Pure Python) لتشتغل فوراً على Termux وأي نظام بدون تثبيت مكتبات ثقيلة.
4. **جمالية نظيفة واحترافية**: اختر ألواناً متناسقة (مثل Obsidian `#090b10` مع Crimson `#ef4444` أو Gold `#f5c451` أو Cyan `#38bdf8`)، وتجنب الفوضى البصرية أو التداخل النصي.
5. **فحص الجودة قبل التسليم**: تحقق من عدم وجود أخطاء نحوية عبر `python3 -m py_compile` وجرّب التشغيل في وضع `static` قبل تسليم الكود.

## الأدوات الجاهزة داخل المهارة
- `scripts/terminal_shapes.py` — رسم كوكب بحلقات (Accretion Planet)، عين متحركة، أو دوامة لولبية في التيرمنال (ثابت أو متحرك، ملوّن Truecolor أو أبيض وأسود).
- `scripts/turtle_shapes.py` — رسومات هندسية بـ `turtle` تشمل زهرة دوار الشمس (`137.5°` Phyllotaxis) والدوامة السداسية القزحية (`59°`).
- `scripts/img_to_ascii.py` — تحويل أي صورة إلى فن ASCII نصي أو ملوّن ANSI من سطر الأوامر (يستخدم Pillow إذا كان مثبتاً).
- `web/index.html` — تطبيق ويب ملف واحد متجاوب بتصميم داكن مع لمسة حمراء قرمزية لتحويل الصور إلى ASCII مع التحكم في العرض والتباين والألوان ونسخ أو تحميل النتيجة.

## أمثلة الاستخدام السريع
```bash
# كوكب بحلقات في التيرمنال (ثابت / ملوّن)
python3 scripts/terminal_shapes.py --shape planet --mode static --theme crimson

# عين متحركة في التيرمنال
python3 scripts/terminal_shapes.py --shape eye --mode animate --theme crimson

# دوامة أبيض وأسود
python3 scripts/terminal_shapes.py --shape spiral --mode static --mono

# رسومات Python Turtle (يحتاج واجهة رسومية)
python3 scripts/turtle_shapes.py --shape sunflower
python3 scripts/turtle_shapes.py --shape hex-spiral

# تحويل صورة إلى ASCII
python3 scripts/img_to_ascii.py photo.jpg --width 80 --color
```
