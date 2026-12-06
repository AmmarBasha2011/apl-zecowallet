# مكتبة zecowallet للغة APL

مكتبة zecowallet للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zecowallet`.

## التثبيت

```
عمار مكتبة تحميل zecowallet
```

أو من داخل مشروعك:

```apl
استورد zecowallet
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zecowallet`، فلازم تكون متسطبة:

```
pip install zecowallet
```

## الكلمات اللي بتضيفها

**117 عنصراً عربياً** (الدوال: 103، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زيكواليت_باكيند_إلى_بي_بايتات` | `zecowallet.backend.to_be_bytes` | دالة |
| `زيكواليت_باكيند_إلى_كوين` | `zecowallet.backend.to_coin` | دالة |
| `زيكواليت_باكيند_احذف_بريفيكس` | `zecowallet.backend.remove_prefix` | دالة |
| `زيكواليت_باكيند_اكاونت_فهرس` | `zecowallet.backend.account_index` | دالة |
| `زيكواليت_باكيند_بارس_اماونت` | `zecowallet.backend.parse_amount` | دالة |
| `زيكواليت_باكيند_بارس_صحيح` | `zecowallet.backend.parse_int` | دالة |
| `زيكواليت_باكيند_بارس_هاردينيد_مسار` | `zecowallet.backend.parse_hardened_path` | دالة |
| `زيكواليت_باكيند_بوبكي_إلى_ادريس` | `zecowallet.backend.pubkey_to_address` | دالة |
| `زيكواليت_باكيند_بيانات_دير` | `zecowallet.backend.data_dir` | دالة |
| `زيكواليت_باكيند_ثرو` | `zecowallet.backend.throw` | دالة |
| `زيكواليت_باكيند_جلب_اكاونت` | `zecowallet.backend.get_account` | دالة |
| `زيكواليت_باكيند_جلب_بلوك` | `zecowallet.backend.get_block` | دالة |
| `زيكواليت_باكيند_جلب_بوير_بريك` | `zecowallet.backend.get_power_price` | دالة |
| `زيكواليت_باكيند_جلب_ترافيك` | `zecowallet.backend.get_traffic` | دالة |
| `زيكواليت_باكيند_جلب_ترانساكتيون_ديتيل` | `zecowallet.backend.get_transaction_detail` | دالة |
| `زيكواليت_باكيند_جينيرات_منيمونيك` | `zecowallet.backend.generate_mnemonic` | دالة |
| `زيكواليت_باكيند_حمّل_إعداد` | `zecowallet.backend.load_config` | دالة |
| `زيكواليت_باكيند_حمّل_كيستور` | `zecowallet.backend.load_keystore` | دالة |
| `زيكواليت_باكيند_ديريف_بريف_سيد` | `zecowallet.backend.derive_priv_seed` | دالة |
| `زيكواليت_باكيند_ديسبلي_مسار` | `zecowallet.backend.display_path` | دالة |
| `زيكواليت_باكيند_ديكريبت_بيلود` | `zecowallet.backend.decrypt_payload` | دالة |
| `زيكواليت_باكيند_ربك` | `zecowallet.backend.rpc` | دالة |
| `زيكواليت_باكيند_ساف_إعداد` | `zecowallet.backend.save_config` | دالة |
| `زيكواليت_باكيند_ساف_كيستور` | `zecowallet.backend.save_keystore` | دالة |
| `زيكواليت_باكيند_ستريب_ركس` | `zecowallet.backend.strip_rx` | دالة |
| `زيكواليت_باكيند_سليب_10_تشيلد` | `zecowallet.backend.slip10_child` | دالة |
| `زيكواليت_باكيند_سليب_10_ماستير` | `zecowallet.backend.slip10_master` | دالة |
| `زيكواليت_باكيند_فاليدات` | `zecowallet.backend.validate` | دالة |
| `زيكواليت_باكيند_فروم_كوين` | `zecowallet.backend.from_coin` | دالة |
| `زيكواليت_باكيند_فورمات_بلوك` | `zecowallet.backend.format_block` | دالة |
| `زيكواليت_باكيند_فورمات_تكس` | `zecowallet.backend.format_tx` | دالة |
| `زيكواليت_باكيند_فيريفي` | `zecowallet.backend.verify` | دالة |
| `زيكواليت_باكيند_هل_هيكس` | `zecowallet.backend.is_hex` | دالة |
| `زيكواليت_باكيند_هل_هيكس_32_ب` | `zecowallet.backend.is_hex32b` | دالة |
| `زيكواليت_باكيند_هل_هيكس_ادريس` | `zecowallet.backend.is_hex_address` | دالة |
| `زيكواليت_باكيند_واليت` | `zecowallet.backend.Wallet` | دالة |
| `زيكواليت_باكيند_واليت_إلى_بيلود` | `zecowallet.backend.Wallet.to_payload` | دالة |
| `زيكواليت_باكيند_واليت_سيجن` | `zecowallet.backend.Wallet.sign` | دالة |
| `زيكواليت_باكيند_واليت_فروم_بريفات_مفتاح` | `zecowallet.backend.Wallet.from_private_key` | دالة |
| `زيكواليت_باكيند_واليت_فروم_بيلود` | `zecowallet.backend.Wallet.from_payload` | دالة |
| `زيكواليت_باكيند_واليت_فروم_منيمونيك` | `zecowallet.backend.Wallet.from_mnemonic` | دالة |
| `زيكواليت_باكيند_يد_25519_بريفات_مفتاح` | `zecowallet.backend.ed25519_private_key` | دالة |
| `زيكواليت_باكيند_يد_25519_بوبليك_مفتاح` | `zecowallet.backend.ed25519_public_key` | دالة |
| `زيكواليت_باكيند_ينسور_دير` | `zecowallet.backend.ensure_dir` | دالة |
| `زيكواليت_باكيند_ينكريبت_بيلود` | `zecowallet.backend.encrypt_payload` | دالة |
| `زيكواليت_مين_G` | `zecowallet.main.G` | دالة |
| `زيكواليت_مين_اب` | `zecowallet.main.App` | دالة |
| `زيكواليت_مين_اب_اسك_فهرس` | `zecowallet.main.App.ask_index` | دالة |
| `زيكواليت_مين_اب_باج` | `zecowallet.main.App.page` | دالة |
| `زيكواليت_مين_اب_بوت` | `zecowallet.main.App.put` | دالة |
| `زيكواليت_مين_اب_بوتسيج` | `zecowallet.main.App.putseg` | دالة |
| `زيكواليت_مين_اب_بودي_أسطر` | `zecowallet.main.App.body_lines` | دالة |
| `زيكواليت_مين_اب_جوارديد` | `zecowallet.main.App.guarded` | دالة |
| `زيكواليت_مين_اب_جيتكي` | `zecowallet.main.App.getkey` | دالة |
| `زيكواليت_مين_اب_دو_ترانسفير` | `zecowallet.main.App.do_transfer` | دالة |
| `زيكواليت_مين_اب_دو_سيجن` | `zecowallet.main.App.do_sign` | دالة |
| `زيكواليت_مين_اب_دو_سيرتش_ادريس` | `zecowallet.main.App.do_search_address` | دالة |
| `زيكواليت_مين_اب_دو_سيرتش_بلوك` | `zecowallet.main.App.do_search_block` | دالة |
| `زيكواليت_مين_اب_دو_سيرتش_تكس` | `zecowallet.main.App.do_search_tx` | دالة |
| `زيكواليت_مين_اب_دو_فيريفي` | `zecowallet.main.App.do_verify` | دالة |
| `زيكواليت_مين_اب_ريبلاك_جوارد` | `zecowallet.main.App.replace_guard` | دالة |
| `زيكواليت_مين_اب_ستارتوب` | `zecowallet.main.App.startup` | دالة |
| `زيكواليت_مين_اب_شغّل` | `zecowallet.main.App.run` | دالة |
| `زيكواليت_مين_اب_ضبط_واليت` | `zecowallet.main.App.set_wallet` | دالة |
| `زيكواليت_مين_اب_فيوير` | `zecowallet.main.App.viewer` | دالة |
| `زيكواليت_مين_اب_قاموس_أزواج` | `zecowallet.main.App.dict_pairs` | دالة |
| `زيكواليت_مين_اب_كف_أسطر` | `zecowallet.main.App.kv_lines` | دالة |
| `زيكواليت_مين_اب_كورسور` | `zecowallet.main.App.cursor` | دالة |
| `زيكواليت_مين_اب_كونفيرم` | `zecowallet.main.App.confirm` | دالة |
| `زيكواليت_مين_اب_مين_مينو` | `zecowallet.main.App.main_menu` | دالة |
| `زيكواليت_مين_اب_مينو` | `zecowallet.main.App.menu` | دالة |
| `زيكواليت_مين_اب_نص_أسطر` | `zecowallet.main.App.text_lines` | دالة |
| `زيكواليت_مين_اب_نص_ينبوت` | `zecowallet.main.App.text_input` | دالة |
| `زيكواليت_مين_اب_نوتيك` | `zecowallet.main.App.notice` | دالة |
| `زيكواليت_مين_اب_نيد_واليت` | `zecowallet.main.App.need_wallet` | دالة |
| `زيكواليت_مين_اب_هيدير` | `zecowallet.main.App.header` | دالة |
| `زيكواليت_مين_اب_واليت_سيتينج` | `zecowallet.main.App.wallet_setting` | دالة |
| `زيكواليت_مين_اب_ورك` | `zecowallet.main.App.work` | دالة |
| `زيكواليت_مين_اب_وس_إنشاء` | `zecowallet.main.App.ws_create` | دالة |
| `زيكواليت_مين_اب_وس_حمّل_كيستور` | `zecowallet.main.App.ws_load_keystore` | دالة |
| `زيكواليت_مين_اب_وس_ربك_ورل` | `zecowallet.main.App.ws_rpc_url` | دالة |
| `زيكواليت_مين_اب_وس_ساف_كيستور` | `zecowallet.main.App.ws_save_keystore` | دالة |
| `زيكواليت_مين_اب_وس_سويتش_اكاونت` | `zecowallet.main.App.ws_switch_account` | دالة |
| `زيكواليت_مين_اب_وس_شو_معلومات` | `zecowallet.main.App.ws_show_info` | دالة |
| `زيكواليت_مين_اب_وس_يكسبورت_سيكريت` | `zecowallet.main.App.ws_export_secret` | دالة |
| `زيكواليت_مين_اب_وس_يمبورت_بريفات_مفتاح` | `zecowallet.main.App.ws_import_private_key` | دالة |
| `زيكواليت_مين_اب_وس_يمبورت_منيمونيك` | `zecowallet.main.App.ws_import_mnemonic` | دالة |
| `زيكواليت_مين_بالانك_واتشير` | `zecowallet.main.BalanceWatcher` | دالة |
| `زيكواليت_مين_بالانك_واتشير_بوك` | `zecowallet.main.BalanceWatcher.poke` | دالة |
| `زيكواليت_مين_بالانك_واتشير_شغّل` | `zecowallet.main.BalanceWatcher.run` | دالة |
| `زيكواليت_مين_بالانك_واتشير_ضبط_ادريس` | `zecowallet.main.BalanceWatcher.set_address` | دالة |
| `زيكواليت_مين_بريبار_ترانسفير` | `zecowallet.main.prepare_transfer` | دالة |
| `زيكواليت_مين_سيجن_ميساج` | `zecowallet.main.sign_message` | دالة |
| `زيكواليت_مين_سيند_ترانسفير` | `zecowallet.main.send_transfer` | دالة |
| `زيكواليت_مين_ضبط_جليفس` | `zecowallet.main.set_glyphs` | دالة |
| `زيكواليت_مين_فمت_تس` | `zecowallet.main.fmt_ts` | دالة |
| `زيكواليت_مين_فيريفي_ميساج` | `zecowallet.main.verify_message` | دالة |
| `زيكواليت_مين_كانسيليد` | `zecowallet.main.Cancelled` | دالة |
| `زيكواليت_مين_كلي` | `zecowallet.main.cli` | دالة |
| `زيكواليت_مين_مسج_دومين` | `zecowallet.main.msg_domain` | دالة |
| `زيكواليت_مين_مين` | `zecowallet.main.main` | دالة |
| `زيكواليت_مين_ينفاليد` | `zecowallet.main.Invalid` | دالة |
| `زيكواليت_مين_ينيت_اترس` | `zecowallet.main.init_attrs` | دالة |
| `زيكواليت_باكيند_COIN_TYPE` | `zecowallet.backend.COIN_TYPE` | ثابت |
| `زيكواليت_باكيند_DATA_DIR` | `zecowallet.backend.DATA_DIR` | ثابت |
| `زيكواليت_باكيند_MAX_FEE` | `zecowallet.backend.MAX_FEE` | ثابت |
| `زيكواليت_باكيند_MAX_TIP` | `zecowallet.backend.MAX_TIP` | ثابت |
| `زيكواليت_باكيند_TX_بريفيكس` | `zecowallet.backend.TX_PREFIX` | ثابت |
| `زيكواليت_باكيند_UNIT` | `zecowallet.backend.UNIT` | ثابت |
| `زيكواليت_باكيند_إعداد_FILE` | `zecowallet.backend.CONFIG_FILE` | ثابت |
| `زيكواليت_باكيند_افتراضي_PATH` | `zecowallet.backend.DEFAULT_PATH` | ثابت |
| `زيكواليت_باكيند_ديسيمالس` | `zecowallet.backend.DECIMALS` | ثابت |
| `زيكواليت_باكيند_كيستور_FILE` | `zecowallet.backend.KEYSTORE_FILE` | ثابت |
| `زيكواليت_مين_ESC` | `zecowallet.main.ESC` | ثابت |
| `زيكواليت_مين_MAX_INDEX` | `zecowallet.main.MAX_INDEX` | ثابت |
| `زيكواليت_مين_MAX_ميساج` | `zecowallet.main.MAX_MESSAGE` | ثابت |
| `زيكواليت_مين_PROOF_LEN` | `zecowallet.main.PROOF_LEN` | ثابت |
