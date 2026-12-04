"""مولّد تلقائياً — مكتبة gdbmongo لـ APL.

مكتبة gdbmongo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gdbmongo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GDBMONGO_FUNCS = {
    "جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور": "gdbmongo.detect_toolchain.ToolchainVersionDetector",
    "جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_بارس_جك_فيرسيون": "gdbmongo.detect_toolchain.ToolchainVersionDetector.parse_gcc_version",
    "جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_بارس_كلانج_فيرسيون": "gdbmongo.detect_toolchain.ToolchainVersionDetector.parse_clang_version",
    "جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_بارس_ليبستدكسكس_بيثون_هوم_فروم_جك_فيرسيون": "gdbmongo.detect_toolchain.ToolchainVersionDetector.parse_libstdcxx_python_home_from_gcc_version",
    "جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_بارس_ليبستدكسكس_بيثون_هوم_فروم_كلانج_فيرسيون": "gdbmongo.detect_toolchain.ToolchainVersionDetector.parse_libstdcxx_python_home_from_clang_version",
    "جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_ديتيكت": "gdbmongo.detect_toolchain.ToolchainVersionDetector.detect",
    "جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_ريديلف": "gdbmongo.detect_toolchain.ToolchainVersionDetector.readelf",
    "جدبمونجو_ديتيكت_تولتشين_تولتشين_فيرسيون_ديتيكتور_لوكات_وبجكوبي": "gdbmongo.detect_toolchain.ToolchainVersionDetector.locate_objcopy",
    "جدبمونجو_ديتيكت_تولتشين_تولتشين_معلومات": "gdbmongo.detect_toolchain.ToolchainInfo",
    "جدبمونجو_ستدليب_برينتيرس_لودير_ريسولف_يمبورت": "gdbmongo.stdlib_printers_loader.resolve_import",
}

GDBMONGO_CONSTS = {
    "جدبمونجو_ستدليب_برينتيرس_لودير_مودول_NAME": "gdbmongo.stdlib_printers_loader.MODULE_NAME",
}

IMPORT_MODULES = ['gdbmongo', 'gdbmongo.detect_toolchain', 'gdbmongo.stdlib_printers_loader']
IMPORT_CHECK = r"(?<![\w.])(?:gdbmongo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GDBMONGO_HELP = [
    "# gdbmongo - مكتبة gdbmongo للغة APL",
]

_GDBMONGO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gdbmongo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GDBMONGO_CONSTS:
        return GDBMONGO_CONSTS[word]
    if word in GDBMONGO_FUNCS:
        return GDBMONGO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GDBMONGO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GDBMONGO_TOKEN.sub(_gdbmongo_replace, text)
