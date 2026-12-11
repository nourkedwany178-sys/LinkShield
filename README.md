# LinkShield

## التشغيل

الموديل (`linkshield_model.pkl`) و `feature_columns.pkl` موجودين جاهزين جنب `app.py`.

1. من الـ terminal جوه الفولدر:

```
pip install -r requirements.txt
python app.py
```

2. افتحي المتصفح على: http://127.0.0.1:5000

## الملفات

| الملف | وظيفته |
|---|---|
| `app.py` | السيرفر: بياخد اللينك، يطلّع الـ features، يسأل الموديل، ويرجّع النتيجة |
| `features.py` | نفس دالة `extract_features` اللي في النوتبوك + أسباب النتيجة |
| `templates/index.html` | الصفحة |
| `requirements.txt` | المكتبات |

## طريقة الفحص

1. لو اللينك لموقع رسمي معروف (يوتيوب، فيسبوك، بنك مصر...) يتقال عليه سليم على طول
2. غير كده: الموديل بيدي نسبة خطر
   - أقل من 40% ← سليم
   - من 40% لـ 70% ← مشبوه
   - أكتر من 70% ← خطر

## الرفع على هوست

- **Render / Railway:** ارفعي الفولدر على GitHub، Start Command: `gunicorn app:app --workers 1 --timeout 120`
- **PythonAnywhere:** ارفعي الفولدر، `pip install -r requirements.txt`، واضبطي WSGI على `app`
- الـ `requirements.txt` مثبّت عليه نسخة scikit-learn اللي اتعمل بيها الموديل، متغيّروهاش.
