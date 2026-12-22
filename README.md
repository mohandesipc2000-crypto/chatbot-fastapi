![Uploading Screenshot 2026-12-22 224843.png…]()
# 🤖 PersianBot

> یک چت‌بات هوشمند فارسی‌زبان با معماری سبک، حافظه‌ی مکالمه و رابط کاربری مدرن — بدون نیاز به VPN.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?logo=fastapi&logoColor=white)
![AvalAI](https://img.shields.io/badge/LLM-AvalAI-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## 📸 نمای پروژه

<p align="center">
  <img src="screenshot.png" alt="PersianBot UI" width="750">
</p>
## ✨ ویژگی‌ها

- 💬 **چت فارسی‌زبان**: پاسخ‌های روان و طبیعی با مدل‌های AvalAI (سازگار با OpenAI).
- 🇮🇷 **بدون نیاز به VPN**: با استفاده از API داخلی AvalAI، درخواست‌ها از IP ایران بدون محدودیت انجام می‌شوند.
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
| **LLM API** | AvalAI (OpenAI-compatible) — مدل `gemini-3.1-flash-lite` |
| **دیتابیس** | SQLite (کتابخانه‌ی استاندارد `sqlite3`) |
| **Frontend** | HTML5, TailwindCSS, Vanilla JavaScript |
| **محیط اجرا** | Python 3.10+ |
| **توزیع موقت** | Cloudflare Tunnel (HTTP/2) |

---

## 🚀 اجرای پروژه (Local)

### ۱. پیش‌نیازها
- Python 3.10 یا بالاتر
- یک API Key از [AvalAI](https://chat.avalai.ir/platform/home)

### ۲. نصب وابستگی‌ها
```bash
pip install -r requirements.txt
