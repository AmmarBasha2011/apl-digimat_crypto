"""مولّد تلقائياً — مكتبة digimat_crypto لـ APL.

مكتبة digimat_crypto للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية digimat.crypto، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIGIMAT_CRYPTO_FUNCS = {
    "ديجيمات_كريبتو_كريبتو_كريبتو_AES_سيفير": "digimat.crypto.crypto.AESCipher",
    "ديجيمات_كريبتو_كريبتو_كريبتو_AES_سيفير_ديكريبت": "digimat.crypto.crypto.AESCipher.decrypt",
    "ديجيمات_كريبتو_كريبتو_كريبتو_AES_سيفير_ينكريبت": "digimat.crypto.crypto.AESCipher.encrypt",
    "ديجيمات_كريبتو_كريبتو_كريبتو_XOR_سيفير": "digimat.crypto.crypto.XORCipher",
    "ديجيمات_كريبتو_كريبتو_كريبتو_XOR_سيفير_ديكريبت": "digimat.crypto.crypto.XORCipher.decrypt",
    "ديجيمات_كريبتو_كريبتو_كريبتو_XOR_سيفير_ينكريبت": "digimat.crypto.crypto.XORCipher.encrypt",
    "ديجيمات_كريبتو_كريبتو_كريبتو_XOR_سيفير_ينكود": "digimat.crypto.crypto.XORCipher.encode",
    "ديجيمات_كريبتو_كريبتو_كريبتو_بلوفيش_سيفير": "digimat.crypto.crypto.BlowfishCipher",
    "ديجيمات_كريبتو_كريبتو_كريبتو_بلوفيش_سيفير_ديكريبت": "digimat.crypto.crypto.BlowfishCipher.decrypt",
    "ديجيمات_كريبتو_كريبتو_كريبتو_بلوفيش_سيفير_ينكريبت": "digimat.crypto.crypto.BlowfishCipher.encrypt",
}

DIGIMAT_CRYPTO_CONSTS = {
}

IMPORT_MODULES = ['digimat.crypto', 'digimat.crypto.crypto']
IMPORT_CHECK = r"(?<![\w.])(?:digimat.crypto)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIGIMAT_CRYPTO_HELP = [
    "# digimat_crypto - مكتبة digimat_crypto للغة APL",
]

_DIGIMAT_CRYPTO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _digimat_crypto_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIGIMAT_CRYPTO_CONSTS:
        return DIGIMAT_CRYPTO_CONSTS[word]
    if word in DIGIMAT_CRYPTO_FUNCS:
        return DIGIMAT_CRYPTO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIGIMAT_CRYPTO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIGIMAT_CRYPTO_TOKEN.sub(_digimat_crypto_replace, text)
