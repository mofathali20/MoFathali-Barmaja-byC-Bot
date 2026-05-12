# 🤖 بوت شرح لغة C

بوت تيليجرام تعليمي لتعلّم لغة C بالعربي، مبني بـ Python وmكتبة pyTelegramBotAPI.

---

## ✨ المميزات

- رسالة ترحيب مع صورة عند `/start`
- أزرار رئيسية ReplyKeyboard بالعربي
- قسم المنهج والأمثلة (PDF)
- قسم أسئلة الامتحانات (PDF)
- كويزات تفاعلية بلغة C
- رابط تحميل Code::Blocks
- قسم بوتاتنا
- معلومات المصمم

---

## 🚀 تشغيل البوت محلياً

### 1. تثبيت المتطلبات

```bash
pip install -r requirements.txt
```

### 2. إعداد التوكن

```bash
# Windows
set TELEGRAM_BOT_TOKEN=your_token_here

# Linux/Mac
export TELEGRAM_BOT_TOKEN=your_token_here
```

### 3. تشغيل البوت

```bash
python main.py
```

---

## ☁️ النشر على Render

1. ارفع المشروع على GitHub
2. افتح [render.com](https://render.com) وأنشئ **Background Worker**
3. اربطه بمستودعك
4. أضف متغير البيئة: `TELEGRAM_BOT_TOKEN = توكنك`
5. أمر التشغيل: `python main.py`
6. انشر! ✅

---

## ☁️ النشر على Railway

1. افتح [railway.app](https://railway.app) وأنشئ مشروعاً جديداً
2. اختر **Deploy from GitHub repo**
3. أضف متغير البيئة: `TELEGRAM_BOT_TOKEN = توكنك`
4. Railway سيكتشف `Procfile` تلقائياً ويشغّل البوت ✅

---

## 📁 هيكل المشروع

```
telegram-bot/
├── main.py           ← الكود الرئيسي للبوت
├── requirements.txt  ← المكتبات المطلوبة
├── Procfile          ← إعدادات Render/Railway
├── runtime.txt       ← إصدار Python
├── .env.example      ← مثال على ملف البيئة
└── files/
    ├── welcome.jpg   ← صورة الترحيب
    ├── curriculum.pdf ← ملف المنهج
    └── exams.pdf     ← ملف الامتحانات
```

---

## ✏️ التخصيص — سهل جداً!

افتح `main.py` وعدّل القسم الأول:

```python
DESIGNER_NAME     = "اسمك هنا"
DESIGNER_USERNAME = "@يوزرنيمك"
DESIGNER_CHANNEL  = "https://t.me/قناتك"
DESIGNER_BIO      = "نبذة عنك"

OUR_BOTS = [
    ("🤖 اسم البوت", "https://t.me/username"),
]
```

لإضافة سؤال كويز جديد، أضف عنصراً لقائمة `QUIZZES`:

```python
{
    "question": "نص السؤال",
    "options": ["خيار 1", "خيار 2", "خيار 3", "خيار 4"],
    "answer": 0,          # رقم الإجابة الصحيحة (يبدأ من 0)
    "explanation": "شرح الإجابة"
},
```

---

## 🔑 الحصول على توكن البوت

1. افتح تيليجرام وابحث عن **@BotFather**
2. أرسل `/newbot`
3. اختر اسماً ويوزرنيماً للبوت
4. انسخ التوكن الذي سيعطيك إياه

---

> صُمِّم بـ ❤️ لمساعدة الطلاب على تعلّم لغة C
