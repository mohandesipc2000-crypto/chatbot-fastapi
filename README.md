# chatbot-fastapi
Simple chatbot with FastAPI
# 🤖 PersianBot

> یک چت‌بات هوشمند فارسی‌زبان با معماری سبک، حافظه‌ی مکالمه و رابط کاربری مدرن.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?logo=fastapi&logoColor=white)
![Groq](https://img.shields.io/badge/LLM-Groq-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ ویژگی‌ها

- 💬 **چت فارسی‌زبان**: پاسخ‌های روان و طبیعی با مدل‌های Groq.
- 🧠 **حافظه‌ی مکالمه**: ذخیره‌سازی ۱۰ پیام آخر در دیتابیس SQLite.
- 🎭 **شخصیت اختصاصی**: استفاده از `System Prompt` برای کنترل لحن و رفتار ربات.
- 🔄 **بارگذاری تاریخچه**: بازیابی خودکار پیام‌های قبلی پس از رفرش صفحه.
- 🗑️ **پاک‌سازی چت**: امکان شروع مکالمه‌ی جدید با یک کلیک.
- 🎨 **رابط کاربری مدرن**: تم تاریک (Dark) با گرادیانت نارنجی، فونت وزیرمتن و کاملاً ریسپانسیو.
- ⚡ **سرعت بالا**: پردازش غیرهمزمان درخواست‌ها با FastAPI.
- 📚 **مستندات خودکار**: رابط Swagger در مسیر `/docs`.

---

## 🛠️ تکنولوژی‌های استفاده‌شده

| بخش | ابزار |
| :--- | :--- |
| **Backend** | FastAPI, Uvicorn, Pydantic |
| **LLM API** | Groq (مدل `openai/gpt-oss-120b`) |
| **دیتابیس** | SQLite (کتابخانه‌ی استاندارد `sqlite3`) |
| **Frontend** | HTML5, TailwindCSS, Vanilla JavaScript |
| **محیط اجرا** | Python 3.10+ |
| **توزیع موقت** | Cloudflare Tunnel |

---

## 🚀 اجرای پروژه (Local)

### ۱. پیش‌نیازها
- Python 3.10 یا بالاتر
- یک API Key رایگان از [Groq Console](https://console.groq.com/)

### ۲. نصب وابستگی‌ها
```bash
pip install -r requirements.txt
