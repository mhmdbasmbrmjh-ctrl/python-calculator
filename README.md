# python-calculator

آلة حاسبة بلغة Python منظمة بهيكل معياري، انتقلت من نموذج أولي في Google Colab إلى مستودع قابل للاختبار والتطوير المستمر.

## هيكل المشروع
- `calc_core.py`: المنطق الحسابي الأساسي (`+`, `-`, `*`, `/`, `**`, `%`, `sqrt`) مع معالجة `ZeroDivisionError` و`ValueError`.
- `storage.py`: حفظ سجل العمليات بصيغتي TXT وJSON بترميز `UTF-8` باستخدام `pathlib`.
- `test_calc_core.py`: اختبارات الوحدة (`unittest`) للعمليات وحالات الخطأ.
- `.github/workflows/tests.yml`: تشغيل الاختبارات تلقائياً عبر GitHub Actions عند كل رفع أو طلب دمج على `main`.

## تشغيل الاختبارات محلياً
```bash
python -m unittest discover -v
```
## تجربة التطبيق مباشرة (Live Demo)
https://6bzy5ktquu.streamlit.app

## واجهة الويب والنشر
- `app.py`: واجهة Streamlit التفاعلية مع سجل العمليات وتصدير `TXT` و`JSON`.
- `requirements.txt`: قائمة الاعتمادات المطلوبة للنشر.
