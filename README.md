Last updated: 2026-12-05

# مكتبة aspy_refactor_imports للغة APL

مكتبة aspy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aspy`.

## التثبيت

```
عمار مكتبة تحميل aspy_refactor_imports
```

أو من داخل مشروعك:

```apl
استورد aspy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aspy`، فلازم تكون متسطبة:

```
pip install aspy.refactor-imports
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 19، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسبي_ريفاكتور_يمبورتس_رتّب_رتّب` | `aspy.refactor_imports.sort.sort` | دالة |
| `اسبي_ريفاكتور_يمبورتس_كلاسيفي_كلاسيفي_يمبورت` | `aspy.refactor_imports.classify.classify_import` | دالة |
| `اسبي_ريفاكتور_يمبورتس_كلاسيفي_يمبورت_نوع` | `aspy.refactor_imports.classify.ImportType` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_صف_لوير` | `aspy.refactor_imports.import_obj.tuple_lower` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت` | `aspy.refactor_imports.import_obj.FromImport` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_إلى_نص` | `aspy.refactor_imports.import_obj.FromImport.to_text` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_رتّب_مفتاح` | `aspy.refactor_imports.import_obj.FromImport.sort_key` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_رتّب_مفتاح_2` | `aspy.refactor_imports.import_obj.FromImportSortKey` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_رتّب_مفتاح_فروم_بيثون_است` | `aspy.refactor_imports.import_obj.FromImportSortKey.from_python_ast` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_فروم_نص` | `aspy.refactor_imports.import_obj.FromImport.from_str` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_قسّم_يمبورتس` | `aspy.refactor_imports.import_obj.FromImport.split_imports` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_وبج_فروم_نص` | `aspy.refactor_imports.import_obj.import_obj_from_str` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت` | `aspy.refactor_imports.import_obj.ImportImport` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_إلى_نص` | `aspy.refactor_imports.import_obj.ImportImport.to_text` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_رتّب_مفتاح` | `aspy.refactor_imports.import_obj.ImportImport.sort_key` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_رتّب_مفتاح_2` | `aspy.refactor_imports.import_obj.ImportImportSortKey` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_رتّب_مفتاح_فروم_بيثون_است` | `aspy.refactor_imports.import_obj.ImportImportSortKey.from_python_ast` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_فروم_نص` | `aspy.refactor_imports.import_obj.ImportImport.from_str` | دالة |
| `اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_قسّم_يمبورتس` | `aspy.refactor_imports.import_obj.ImportImport.split_imports` | دالة |
| `اسبي_ريفاكتور_يمبورتس_كلاسيفي_باكاجيس_PATH` | `aspy.refactor_imports.classify.PACKAGES_PATH` | ثابت |
| `اسبي_ريفاكتور_يمبورتس_كلاسيفي_يمبورت_نوع_THIRD_PARTY` | `aspy.refactor_imports.classify.ImportType.THIRD_PARTY` | ثابت |
| `اسبي_ريفاكتور_يمبورتس_كلاسيفي_يمبورت_نوع_ابليكاتيون` | `aspy.refactor_imports.classify.ImportType.APPLICATION` | ثابت |
| `اسبي_ريفاكتور_يمبورتس_كلاسيفي_يمبورت_نوع_بويلتين` | `aspy.refactor_imports.classify.ImportType.BUILTIN` | ثابت |
| `اسبي_ريفاكتور_يمبورتس_كلاسيفي_يمبورت_نوع_فوتور` | `aspy.refactor_imports.classify.ImportType.FUTURE` | ثابت |
