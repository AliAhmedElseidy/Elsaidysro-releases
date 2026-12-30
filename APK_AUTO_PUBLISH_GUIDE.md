# JOBSRO — Automatic Android APK Build, Publish & Website Update Guide

هذا الدليل يوثّق خط CI/CD التلقائي لبناء والتحقق من ونشر ملفات APK إلى موقع [https://hag.elsaidy.org/download](https://hag.elsaidy.org/download) دون تدخل يدوي ودون حذف أي إصدار سابق.

## 1. كيف يتم إصدار APK جديد؟
1. حدّث `version/name` و`version/code` داخل `Elsaidysro-android/export_presets.cfg` (لا تغيّر `org.elsaidy.sro.jobsro.test` أو `PROTO=10`).
2. ارفع التغيير إلى `main` وأنشئ **GitHub Release** أو **Tag** يبدأ بـ `v*` (مثل `v0.10.0`)، أو شغّل workflow **`Android CI, Build & Auto-Publish`** يدويًا مع تفعيل خيار `publish: true` وإدخال `release_notes`.

## 2. كيف يعمل النشر التلقائي (Atomic Pipeline)؟
1. **البناء والتحقق (GitHub Actions):**
   - يبني APK ARM64 عبر Godot `4.7.2-stable` بالـ preset المعتمد `Android-Elsaidy-Test-v8-Candidate`.
   - يوقّع إصدار Release باستخدام GitHub Secrets فقط (**يرفض النشر** إن لم توجد مفاتيح التوقيع).
   - يتحقق من CRC، وABI (`arm64-v8a` فقط)، و`package ID`، و`hag.elsaidy.org` داخل `project.binary`، وعدم وجود `.pck` أو ملفات أسرار.
   - يحسب `sha256` و`fileSize` و`buildDate`.
2. **الرفع الآمن والنشر الذري (VPS `/opt/jobsro-release/publish_apk.py`):**
   - يرفع الملف عبر `scp` بمفتاح SSH من GitHub Secrets إلى `/opt/jobsro-release/incoming/`.
   - يعيد فحص الملف وحجمه وبصمته ومحتواه على السيرفر قبل لمس أي ملف حي.
   - ينشئ نسخة احتياطية مؤرخة من `releases.json` داخل `/opt/JOBSRO_STAGING/backups/apk_releases/`.
   - ينسخ الـ APK ذريًا (`fsync` + `os.replace`) إلى `/var/www/jobsro-downloads/` ويرفض الكتابة فوق أي إصدار سابق بمحتوى مختلف.
   - يحوّل الرابط الثابت `/var/www/jobsro-downloads/latest.apk` ذريًا إلى الإصدار الجديد.
   - يحدّث `/var/www/elsaidy-site/data/releases.json` ذريًا مع تحويل الإصدارات السابقة تلقائيًا إلى `Previous`.
3. **التحقق الخارجي:**
   - يقرأ `https://hag.elsaidy.org/downloads/releases.json` ويحمّل APK من رابط الموقع ويتأكد من مطابقة `SHA-256`.
   - صفحة [https://hag.elsaidy.org/download](https://hag.elsaidy.org/download) تقرأ البيانات مباشرةً دون cache فتُحدّث تلقائيًا فور نجاح التحقق فقط.

## 3. كيف يتم Rollback لإصدار سابق؟
لا يُحذف أي APK سابق أبدًا. للرجوع مثلًا إلى `versionCode = 9`:
```bash
python3 /opt/jobsro-release/rollback_apk.py --to-version-code 9
```
- يتحقق من وجود الملف وتطابق بصمته SHA-256، ويأخذ نسخة احتياطية من `releases.json`، ويعيد ربط `latest.apk` وتحديث حالة `Latest / Previous` ذريًا دون حذف الإصدار الأحدث.

## 4. كيف نراجع سجل الإصدارات؟
- من المتصفح: `https://hag.elsaidy.org/download`
- كـ JSON حي (بدون cache):
  - `https://hag.elsaidy.org/downloads/releases.json`
  - `https://hag.elsaidy.org/site-data/releases.json`
- رابط أحدث APK ثابت: `https://hag.elsaidy.org/downloads/latest.apk`

## 5. GitHub Secrets المطلوبة (أسماء فقط — ممنوع وضع القيم داخل الكود أو Git)
في إعدادات مستودع `AliAhmedElseidy/Elsaidysro-android` (`Settings → Secrets and variables → Actions`):
- `ANDROID_KEYSTORE_B64`: ملف الـ keystore بترميز base64 (لتوقيع إصدار Release).
- `ANDROID_KEY_ALIAS`: اسم الـ alias داخل الـ keystore.
- `ANDROID_KEYSTORE_PASS`: كلمة مرور الـ keystore.
- `DEPLOY_HOST`: عنوان السيرفر أو الدومين.
- `DEPLOY_USER`: مستخدم SSH المخصّص للنشر.
- `DEPLOY_SSH_KEY`: مفتاح SSH الخاص للنشر.
- `DEPLOY_PORT` *(اختياري — الافتراضي `22`)*.
- `DEPLOY_HOST_KEY` *(اختياري وموصى به — بصمة `known_hosts` للسيرفر)*.
