Last updated: 2026-12-19

# مكتبة typechecks للغة APL

مكتبة typechecks للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `typechecks`.

## التثبيت

```
عمار مكتبة تحميل typechecks
```

أو من داخل مشروعك:

```apl
استورد typechecks
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `typechecks`، فلازم تكون متسطبة:

```
pip install typechecks
```

## الكلمات اللي بتضيفها

**6 عنصراً عربياً** (الدوال: 6، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تايب_تشيكس_ريكوير_نص` | `typechecks.require_string` | دالة |
| `تايب_تشيكس_ريكوير_يتيرابل_من` | `typechecks.require_iterable_of` | دالة |
| `تايب_تشيكس_ريكوير_ينتيجير` | `typechecks.require_integer` | دالة |
| `تايب_تشيكس_ريكوير_ينستانك` | `typechecks.require_instance` | دالة |
| `تايب_تشيكس_هل_نص` | `typechecks.is_string` | دالة |
| `تايب_تشيكس_هل_ينتيجير` | `typechecks.is_integer` | دالة |
