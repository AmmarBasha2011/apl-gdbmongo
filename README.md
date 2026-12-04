# مكتبة gdbmongo للغة APL

مكتبة gdbmongo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gdbmongo`.

## التثبيت

```
عمار مكتبة تحميل gdbmongo
```

أو من داخل مشروعك:

```apl
استورد gdbmongo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gdbmongo`، فلازم تكون متسطبة:

```
pip install gdbmongo
```

## الكلمات اللي بتضيفها

**11 عنصراً عربياً** (الدوال: 10، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور` | `gdbmongo.detect_toolchain.ToolchainVersionDetector` | دالة |
| `جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_بارس_جك_فيرسيون` | `gdbmongo.detect_toolchain.ToolchainVersionDetector.parse_gcc_version` | دالة |
| `جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_بارس_كلانج_فيرسيون` | `gdbmongo.detect_toolchain.ToolchainVersionDetector.parse_clang_version` | دالة |
| `جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_بارس_ليبستدكسكس_بيثون_هوم_فروم_جك_فيرسيون` | `gdbmongo.detect_toolchain.ToolchainVersionDetector.parse_libstdcxx_python_home_from_gcc_version` | دالة |
| `جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_بارس_ليبستدكسكس_بيثون_هوم_فروم_كلانج_فيرسيون` | `gdbmongo.detect_toolchain.ToolchainVersionDetector.parse_libstdcxx_python_home_from_clang_version` | دالة |
| `جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_ديتيكت` | `gdbmongo.detect_toolchain.ToolchainVersionDetector.detect` | دالة |
| `جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_ريديلف` | `gdbmongo.detect_toolchain.ToolchainVersionDetector.readelf` | دالة |
| `جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_لوكات_وبجكوبي` | `gdbmongo.detect_toolchain.ToolchainVersionDetector.locate_objcopy` | دالة |
| `جدبمونجو_ديتيكت_تولتشين_تولتشين_معلومات` | `gdbmongo.detect_toolchain.ToolchainInfo` | دالة |
| `جدبمونجو_ستدليب_برينتيرس_لودير_ريسولف_يمبورت` | `gdbmongo.stdlib_printers_loader.resolve_import` | دالة |
| `جدبمونجو_ستدليب_برينتيرس_لودير_مودول_NAME` | `gdbmongo.stdlib_printers_loader.MODULE_NAME` | ثابت |
