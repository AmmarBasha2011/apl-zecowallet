"""مولّد تلقائياً — مكتبة zecowallet لـ APL.

مكتبة zecowallet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zecowallet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZECOWALLET_FUNCS = {
    "زيكواليت_باكيند_إلى_بي_بايتات": "zecowallet.backend.to_be_bytes",
    "زيكواليت_باكيند_إلى_كوين": "zecowallet.backend.to_coin",
    "زيكواليت_باكيند_احذف_بريفيكس": "zecowallet.backend.remove_prefix",
    "زيكواليت_باكيند_اكاونت_فهرس": "zecowallet.backend.account_index",
    "زيكواليت_باكيند_بارس_اماونت": "zecowallet.backend.parse_amount",
    "زيكواليت_باكيند_بارس_صحيح": "zecowallet.backend.parse_int",
    "زيكواليت_باكيند_بارس_هاردينيد_مسار": "zecowallet.backend.parse_hardened_path",
    "زيكواليت_باكيند_بوبكي_إلى_ادريس": "zecowallet.backend.pubkey_to_address",
    "زيكواليت_باكيند_بيانات_دير": "zecowallet.backend.data_dir",
    "زيكواليت_باكيند_ثرو": "zecowallet.backend.throw",
    "زيكواليت_باكيند_جلب_اكاونت": "zecowallet.backend.get_account",
    "زيكواليت_باكيند_جلب_بلوك": "zecowallet.backend.get_block",
    "زيكواليت_باكيند_جلب_بوير_بريك": "zecowallet.backend.get_power_price",
    "زيكواليت_باكيند_جلب_ترافيك": "zecowallet.backend.get_traffic",
    "زيكواليت_باكيند_جلب_ترانساكتيون_ديتيل": "zecowallet.backend.get_transaction_detail",
    "زيكواليت_باكيند_جينيرات_منيمونيك": "zecowallet.backend.generate_mnemonic",
    "زيكواليت_باكيند_حمّل_إعداد": "zecowallet.backend.load_config",
    "زيكواليت_باكيند_حمّل_كيستور": "zecowallet.backend.load_keystore",
    "زيكواليت_باكيند_ديريف_بريف_سيد": "zecowallet.backend.derive_priv_seed",
    "زيكواليت_باكيند_ديسبلي_مسار": "zecowallet.backend.display_path",
    "زيكواليت_باكيند_ديكريبت_بيلود": "zecowallet.backend.decrypt_payload",
    "زيكواليت_باكيند_ربك": "zecowallet.backend.rpc",
    "زيكواليت_باكيند_ساف_إعداد": "zecowallet.backend.save_config",
    "زيكواليت_باكيند_ساف_كيستور": "zecowallet.backend.save_keystore",
    "زيكواليت_باكيند_ستريب_ركس": "zecowallet.backend.strip_rx",
    "زيكواليت_باكيند_سليب_10_تشيلد": "zecowallet.backend.slip10_child",
    "زيكواليت_باكيند_سليب_10_ماستير": "zecowallet.backend.slip10_master",
    "زيكواليت_باكيند_فاليدات": "zecowallet.backend.validate",
    "زيكواليت_باكيند_فروم_كوين": "zecowallet.backend.from_coin",
    "زيكواليت_باكيند_فورمات_بلوك": "zecowallet.backend.format_block",
    "زيكواليت_باكيند_فورمات_تكس": "zecowallet.backend.format_tx",
    "زيكواليت_باكيند_فيريفي": "zecowallet.backend.verify",
    "زيكواليت_باكيند_هل_هيكس": "zecowallet.backend.is_hex",
    "زيكواليت_باكيند_هل_هيكس_32_ب": "zecowallet.backend.is_hex32b",
    "زيكواليت_باكيند_هل_هيكس_ادريس": "zecowallet.backend.is_hex_address",
    "زيكواليت_باكيند_واليت": "zecowallet.backend.Wallet",
    "زيكواليت_باكيند_واليت_إلى_بيلود": "zecowallet.backend.Wallet.to_payload",
    "زيكواليت_باكيند_واليت_سيجن": "zecowallet.backend.Wallet.sign",
    "زيكواليت_باكيند_واليت_فروم_بريفات_مفتاح": "zecowallet.backend.Wallet.from_private_key",
    "زيكواليت_باكيند_واليت_فروم_بيلود": "zecowallet.backend.Wallet.from_payload",
    "زيكواليت_باكيند_واليت_فروم_منيمونيك": "zecowallet.backend.Wallet.from_mnemonic",
    "زيكواليت_باكيند_يد_25519_بريفات_مفتاح": "zecowallet.backend.ed25519_private_key",
    "زيكواليت_باكيند_يد_25519_بوبليك_مفتاح": "zecowallet.backend.ed25519_public_key",
    "زيكواليت_باكيند_ينسور_دير": "zecowallet.backend.ensure_dir",
    "زيكواليت_باكيند_ينكريبت_بيلود": "zecowallet.backend.encrypt_payload",
    "زيكواليت_مين_G": "zecowallet.main.G",
    "زيكواليت_مين_اب": "zecowallet.main.App",
    "زيكواليت_مين_اب_اسك_فهرس": "zecowallet.main.App.ask_index",
    "زيكواليت_مين_اب_باج": "zecowallet.main.App.page",
    "زيكواليت_مين_اب_بوت": "zecowallet.main.App.put",
    "زيكواليت_مين_اب_بوتسيج": "zecowallet.main.App.putseg",
    "زيكواليت_مين_اب_بودي_أسطر": "zecowallet.main.App.body_lines",
    "زيكواليت_مين_اب_جوارديد": "zecowallet.main.App.guarded",
    "زيكواليت_مين_اب_جيتكي": "zecowallet.main.App.getkey",
    "زيكواليت_مين_اب_دو_ترانسفير": "zecowallet.main.App.do_transfer",
    "زيكواليت_مين_اب_دو_سيجن": "zecowallet.main.App.do_sign",
    "زيكواليت_مين_اب_دو_سيرتش_ادريس": "zecowallet.main.App.do_search_address",
    "زيكواليت_مين_اب_دو_سيرتش_بلوك": "zecowallet.main.App.do_search_block",
    "زيكواليت_مين_اب_دو_سيرتش_تكس": "zecowallet.main.App.do_search_tx",
    "زيكواليت_مين_اب_دو_فيريفي": "zecowallet.main.App.do_verify",
    "زيكواليت_مين_اب_ريبلاك_جوارد": "zecowallet.main.App.replace_guard",
    "زيكواليت_مين_اب_ستارتوب": "zecowallet.main.App.startup",
    "زيكواليت_مين_اب_شغّل": "zecowallet.main.App.run",
    "زيكواليت_مين_اب_ضبط_واليت": "zecowallet.main.App.set_wallet",
    "زيكواليت_مين_اب_فيوير": "zecowallet.main.App.viewer",
    "زيكواليت_مين_اب_قاموس_أزواج": "zecowallet.main.App.dict_pairs",
    "زيكواليت_مين_اب_كف_أسطر": "zecowallet.main.App.kv_lines",
    "زيكواليت_مين_اب_كورسور": "zecowallet.main.App.cursor",
    "زيكواليت_مين_اب_كونفيرم": "zecowallet.main.App.confirm",
    "زيكواليت_مين_اب_مين_مينو": "zecowallet.main.App.main_menu",
    "زيكواليت_مين_اب_مينو": "zecowallet.main.App.menu",
    "زيكواليت_مين_اب_نص_أسطر": "zecowallet.main.App.text_lines",
    "زيكواليت_مين_اب_نص_ينبوت": "zecowallet.main.App.text_input",
    "زيكواليت_مين_اب_نوتيك": "zecowallet.main.App.notice",
    "زيكواليت_مين_اب_نيد_واليت": "zecowallet.main.App.need_wallet",
    "زيكواليت_مين_اب_هيدير": "zecowallet.main.App.header",
    "زيكواليت_مين_اب_واليت_سيتينج": "zecowallet.main.App.wallet_setting",
    "زيكواليت_مين_اب_ورك": "zecowallet.main.App.work",
    "زيكواليت_مين_اب_وس_إنشاء": "zecowallet.main.App.ws_create",
    "زيكواليت_مين_اب_وس_حمّل_كيستور": "zecowallet.main.App.ws_load_keystore",
    "زيكواليت_مين_اب_وس_ربك_ورل": "zecowallet.main.App.ws_rpc_url",
    "زيكواليت_مين_اب_وس_ساف_كيستور": "zecowallet.main.App.ws_save_keystore",
    "زيكواليت_مين_اب_وس_سويتش_اكاونت": "zecowallet.main.App.ws_switch_account",
    "زيكواليت_مين_اب_وس_شو_معلومات": "zecowallet.main.App.ws_show_info",
    "زيكواليت_مين_اب_وس_يكسبورت_سيكريت": "zecowallet.main.App.ws_export_secret",
    "زيكواليت_مين_اب_وس_يمبورت_بريفات_مفتاح": "zecowallet.main.App.ws_import_private_key",
    "زيكواليت_مين_اب_وس_يمبورت_منيمونيك": "zecowallet.main.App.ws_import_mnemonic",
    "زيكواليت_مين_بالانك_واتشير": "zecowallet.main.BalanceWatcher",
    "زيكواليت_مين_بالانك_واتشير_بوك": "zecowallet.main.BalanceWatcher.poke",
    "زيكواليت_مين_بالانك_واتشير_شغّل": "zecowallet.main.BalanceWatcher.run",
    "زيكواليت_مين_بالانك_واتشير_ضبط_ادريس": "zecowallet.main.BalanceWatcher.set_address",
    "زيكواليت_مين_بريبار_ترانسفير": "zecowallet.main.prepare_transfer",
    "زيكواليت_مين_سيجن_ميساج": "zecowallet.main.sign_message",
    "زيكواليت_مين_سيند_ترانسفير": "zecowallet.main.send_transfer",
    "زيكواليت_مين_ضبط_جليفس": "zecowallet.main.set_glyphs",
    "زيكواليت_مين_فمت_تس": "zecowallet.main.fmt_ts",
    "زيكواليت_مين_فيريفي_ميساج": "zecowallet.main.verify_message",
    "زيكواليت_مين_كانسيليد": "zecowallet.main.Cancelled",
    "زيكواليت_مين_كلي": "zecowallet.main.cli",
    "زيكواليت_مين_مسج_دومين": "zecowallet.main.msg_domain",
    "زيكواليت_مين_مين": "zecowallet.main.main",
    "زيكواليت_مين_ينفاليد": "zecowallet.main.Invalid",
    "زيكواليت_مين_ينيت_اترس": "zecowallet.main.init_attrs",
}

ZECOWALLET_CONSTS = {
    "زيكواليت_باكيند_COIN_TYPE": "zecowallet.backend.COIN_TYPE",
    "زيكواليت_باكيند_DATA_DIR": "zecowallet.backend.DATA_DIR",
    "زيكواليت_باكيند_MAX_FEE": "zecowallet.backend.MAX_FEE",
    "زيكواليت_باكيند_MAX_TIP": "zecowallet.backend.MAX_TIP",
    "زيكواليت_باكيند_TX_بريفيكس": "zecowallet.backend.TX_PREFIX",
    "زيكواليت_باكيند_UNIT": "zecowallet.backend.UNIT",
    "زيكواليت_باكيند_إعداد_FILE": "zecowallet.backend.CONFIG_FILE",
    "زيكواليت_باكيند_افتراضي_PATH": "zecowallet.backend.DEFAULT_PATH",
    "زيكواليت_باكيند_ديسيمالس": "zecowallet.backend.DECIMALS",
    "زيكواليت_باكيند_كيستور_FILE": "zecowallet.backend.KEYSTORE_FILE",
    "زيكواليت_مين_ESC": "zecowallet.main.ESC",
    "زيكواليت_مين_MAX_INDEX": "zecowallet.main.MAX_INDEX",
    "زيكواليت_مين_MAX_ميساج": "zecowallet.main.MAX_MESSAGE",
    "زيكواليت_مين_PROOF_LEN": "zecowallet.main.PROOF_LEN",
}

IMPORT_MODULES = ['zecowallet', 'zecowallet.backend', 'zecowallet.main']
IMPORT_CHECK = r"(?<![\w.])(?:zecowallet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZECOWALLET_HELP = [
    "# zecowallet - مكتبة zecowallet للغة APL",
]

_ZECOWALLET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zecowallet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZECOWALLET_CONSTS:
        return ZECOWALLET_CONSTS[word]
    if word in ZECOWALLET_FUNCS:
        return ZECOWALLET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZECOWALLET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZECOWALLET_TOKEN.sub(_zecowallet_replace, text)
