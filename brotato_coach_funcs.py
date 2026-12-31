"""مولّد تلقائياً — مكتبة brotato_coach لـ APL.

مكتبة brotato_coach للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية brotato_coach، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BROTATO_COACH_FUNCS = {
    "مكتبة_انسويرس_تشاراكتير_كلاس_سينيرجي": "brotato_coach.answers.character_class_synergy",
    "مكتبة_انسويرس_حالة_جرادينت": "brotato_coach.answers.stat_gradient",
    "مكتبة_انسويرس_حالة_ديسبلي_قيمة": "brotato_coach.answers.stat_display_value",
    "مكتبة_انسويرس_ديسبلي_إحصاءات": "brotato_coach.answers.display_stats",
    "مكتبة_انسويرس_كومبار_ميرج_باثس": "brotato_coach.answers.compare_merge_paths",
    "مكتبة_انسويرس_كومبار_ويبونس": "brotato_coach.answers.compare_weapons",
    "مكتبة_انسويرس_لوداوت_ضبط_بونوسيس": "brotato_coach.answers.loadout_set_bonuses",
    "مكتبة_انسويرس_ويبون_دبس": "brotato_coach.answers.weapon_dps",
    "مكتبة_انسويرس_يفالوات_شغّل": "brotato_coach.answers.evaluate_run",
    "مكتبة_انسويرس_يكسبلين_حالة": "brotato_coach.answers.explain_stat",
    "مكتبة_بويلديرس_اتشيفيمينتس_بارس_اتشيفيمينت_لوكاليزاتيونس_كسف": "brotato_coach.builders.achievements.parse_achievement_localizations_csv",
    "مكتبة_بويلديرس_اتشيفيمينتس_بويلد_اتشيفيمينت_ريكورد": "brotato_coach.builders.achievements.build_achievement_record",
    "مكتبة_بويلديرس_اتشيفيمينتس_ميرج_اتشيفيمينت_ريكوردس": "brotato_coach.builders.achievements.merge_achievement_records",
    "مكتبة_بويلديرس_بروفينانك_ديتيكت_ساورك": "brotato_coach.builders.provenance.detect_source",
    "مكتبة_بويلديرس_تشاراكتيرس_بويلد_تشاراكتير_ريكورد": "brotato_coach.builders.characters.build_character_record",
    "مكتبة_بويلديرس_تيميستامبس_فورمات_جينيراتيد_عند": "brotato_coach.builders.timestamps.format_generated_at",
    "مكتبة_بويلديرس_ديسكوفير_جد_تشاراكتير_ديرس": "brotato_coach.builders.discover.find_character_dirs",
    "مكتبة_بويلديرس_ديسكوفير_جد_تشالينج_باثس": "brotato_coach.builders.discover.find_challenge_paths",
    "مكتبة_بويلديرس_ديسكوفير_جد_زون_وافيس": "brotato_coach.builders.discover.find_zone_waves",
    "مكتبة_بويلديرس_ديسكوفير_جد_ضبط_ديرس": "brotato_coach.builders.discover.find_set_dirs",
    "مكتبة_بويلديرس_ديسكوفير_جد_عنصر_ديرس": "brotato_coach.builders.discover.find_item_dirs",
    "مكتبة_بويلديرس_ديسكوفير_جد_ويبون_ديرس": "brotato_coach.builders.discover.find_weapon_dirs",
    "مكتبة_بويلديرس_ديسكوفير_جد_ينيمي_ديرس": "brotato_coach.builders.discover.find_enemy_dirs",
    "مكتبة_بويلديرس_ديسكوفير_كوفيراج_ريبورت": "brotato_coach.builders.discover.coverage_report",
    "مكتبة_بويلديرس_سيتس_بويلد_ضبط_ريكورد": "brotato_coach.builders.sets.build_set_record",
    "مكتبة_بويلديرس_عناصر_بويلد_عنصر_ريكورد": "brotato_coach.builders.items.build_item_record",
    "مكتبة_بويلديرس_فيرسيون_بارس_جام_فيرسيون": "brotato_coach.builders.version.parse_game_version",
    "مكتبة_بويلديرس_كلاسيفيكاتيونس_كلاسيفي_يفيكت": "brotato_coach.builders.classifications.classify_effect",
    "مكتبة_بويلديرس_لوكاليزاتيون_بارس_ترانسلاتيونس_كسف": "brotato_coach.builders.localization.parse_translations_csv",
    "مكتبة_بويلديرس_لوكاليزاتيون_ريسولف_نص": "brotato_coach.builders.localization.resolve_text",
    "مكتبة_بويلديرس_وافيس_بويلد_واف_ريكورد": "brotato_coach.builders.waves.build_wave_record",
    "مكتبة_بويلديرس_وافيس_ينيمي_يد_فروم_ونيت_سين": "brotato_coach.builders.waves.enemy_id_from_unit_scene",
    "مكتبة_بويلديرس_ويبونس_بويلد_ويبون_ريكورد": "brotato_coach.builders.weapons.build_weapon_record",
    "مكتبة_بويلديرس_ينيميس_بويلد_ينيمي_ريكورد": "brotato_coach.builders.enemies.build_enemy_record",
    "مكتبة_بيستياري_جلب_ينيمي": "brotato_coach.bestiary.get_enemy",
    "مكتبة_بيستياري_قائمة_ينيميس": "brotato_coach.bestiary.list_enemies",
    "مكتبة_بيستياري_واف_كومبوسيتيون": "brotato_coach.bestiary.wave_composition",
    "مكتبة_بيستياري_واف_كونتيكست": "brotato_coach.bestiary.wave_context",
    "مكتبة_بيستياري_يفيكتيف_إحصاءات": "brotato_coach.bestiary.effective_stats",
    "مكتبة_تريس_بارس_تريس": "brotato_coach.tres.parse_tres",
    "مكتبة_تريس_تريس_دوك": "brotato_coach.tres.TresDoc",
    "مكتبة_داتاسيت_اجريجات_ونموديليد_يفيكتس": "brotato_coach.dataset.aggregate_unmodeled_effects",
    "مكتبة_داتاسيت_اسيمبل_داتاسيت": "brotato_coach.dataset.assemble_dataset",
    "مكتبة_داتاسيت_حمّل_داتاسيت": "brotato_coach.dataset.load_dataset",
    "مكتبة_داتاسيت_فاليدات_داتاسيت": "brotato_coach.dataset.validate_dataset",
    "مكتبة_رونفيل_بارس_شغّل": "brotato_coach.runfile.parse_run",
    "مكتبة_رونفيل_جودوت_نص_هاش": "brotato_coach.runfile.godot_string_hash",
    "مكتبة_رونفيل_حمّل_شغّل": "brotato_coach.runfile.load_run",
    "مكتبة_رونفيل_شغّل_فورمات_خطأ": "brotato_coach.runfile.RunFormatError",
    "مكتبة_ستشيماس_إحصاءات": "brotato_coach.schemas.Stats",
    "مكتبة_ستشيماس_إحصاءات_اس_قاموس": "brotato_coach.schemas.Stats.as_dict",
    "مكتبة_سيرفير_بويلد_سيرفير": "brotato_coach.server.build_server",
    "مكتبة_سيرفير_مين": "brotato_coach.server.main",
    "مكتبة_سين_بارس_سين_نود": "brotato_coach.scene.parse_scene_node",
    "مكتبة_كالك_بير_هيت_داماج": "brotato_coach.calc.per_hit_damage",
    "مكتبة_كالك_جام_راوند": "brotato_coach.calc.game_round",
    "مكتبة_كالك_جام_صحيح": "brotato_coach.calc.game_int",
    "مكتبة_كالك_حالة_اوار_دورة_وقت": "brotato_coach.calc.stat_aware_cycle_time",
    "مكتبة_كالك_حالة_قيمة": "brotato_coach.calc.stat_value",
    "مكتبة_كالك_كادينك_بروفيل": "brotato_coach.calc.cadence_profile",
    "مكتبة_كالك_كولدون_تذبذب": "brotato_coach.calc.cooldown_jitter",
    "مكتبة_كالك_ويبون_دبس_بروفيل": "brotato_coach.calc.weapon_dps_profile",
    "مكتبة_كالك_يفيكتيف_كولدون": "brotato_coach.calc.effective_cooldown",
    "مكتبة_كالك_يكسبيكتيد_هيت_داماج": "brotato_coach.calc.expected_hit_damage",
    "مكتبة_كويري_جلب_تشاراكتير": "brotato_coach.query.get_character",
    "مكتبة_كويري_جلب_ضبط": "brotato_coach.query.get_set",
    "مكتبة_كويري_جلب_عنصر": "brotato_coach.query.get_item",
    "مكتبة_كويري_جلب_ويبون": "brotato_coach.query.get_weapon",
    "مكتبة_كويري_سوجيست": "brotato_coach.query.suggest",
    "مكتبة_كويري_قائمة_تشاراكتيرس": "brotato_coach.query.list_characters",
    "مكتبة_كويري_قائمة_عناصر": "brotato_coach.query.list_items",
    "مكتبة_كويري_قائمة_ويبونس": "brotato_coach.query.list_weapons",
    "مكتبة_ورينتاتيون_اقرأ_مي_بيلود": "brotato_coach.orientation.read_me_payload",
    "مكتبة_يفالوات_يفالوات_عنصر_فور_بويلد": "brotato_coach.evaluate.evaluate_item_for_build",
}

BROTATO_COACH_CONSTS = {
    "مكتبة_انسويرس_ونيفيرسال_جرادينت_STATS": "brotato_coach.answers._UNIVERSAL_GRADIENT_STATS",
    "مكتبة_بويلديرس_اتشيفيمينتس_ITEM_ID_بريفيكس": "brotato_coach.builders.achievements.ITEM_ID_PREFIX",
    "مكتبة_بويلديرس_اتشيفيمينتس_LOC_فيلدس": "brotato_coach.builders.achievements._LOC_FIELDS",
    "مكتبة_بويلديرس_اتشيفيمينتس_تشاراكتير_ID_بريفيكس": "brotato_coach.builders.achievements.CHARACTER_ID_PREFIX",
    "مكتبة_بويلديرس_اتشيفيمينتس_ريوارد_TYPE": "brotato_coach.builders.achievements._REWARD_TYPE",
    "مكتبة_بويلديرس_اتشيفيمينتس_ويبون_ID_بريفيكس": "brotato_coach.builders.achievements.WEAPON_ID_PREFIX",
    "مكتبة_بويلديرس_بروكس_BURN_MODEL": "brotato_coach.builders.procs._BURN_MODEL",
    "مكتبة_بويلديرس_بروكس_كومبانيون_بروجيكتيل_MODEL": "brotato_coach.builders.procs._COMPANION_PROJECTILE_MODEL",
    "مكتبة_بويلديرس_بروكس_يكسبلود_MODEL": "brotato_coach.builders.procs._EXPLODE_MODEL",
    "مكتبة_بويلديرس_ديسكوفير_ITEM_ID_بريفيكس": "brotato_coach.builders.discover.ITEM_ID_PREFIX",
    "مكتبة_بويلديرس_ديسكوفير_تشاراكتير_ID_بريفيكس": "brotato_coach.builders.discover.CHARACTER_ID_PREFIX",
    "مكتبة_بويلديرس_ديسكوفير_كومبانيون_فيلدس": "brotato_coach.builders.discover._COMPANION_FIELDS",
    "مكتبة_بويلديرس_ديسكوفير_ويبون_ID_بريفيكس": "brotato_coach.builders.discover.WEAPON_ID_PREFIX",
    "مكتبة_بويلديرس_عناصر_CAP_STAT_MAP": "brotato_coach.builders.items._CAP_STAT_MAP",
    "مكتبة_بويلديرس_عناصر_داماج_TAGS": "brotato_coach.builders.items._DAMAGE_TAGS",
    "مكتبة_بويلديرس_ميتشانيكس_ويبون_سكالينج": "brotato_coach.builders.mechanics._WEAPON_SCALING",
    "مكتبة_بويلديرس_ينيميس_بيهافيور_KIND": "brotato_coach.builders.enemies._BEHAVIOR_KIND",
    "مكتبة_بيستياري_ELITE_HORDE_LABEL": "brotato_coach.bestiary._ELITE_HORDE_LABEL",
    "مكتبة_بيستياري_سكاليس_WITH": "brotato_coach.bestiary._SCALES_WITH",
    "مكتبة_داتاسيت_داتاسيت_فيرسيون": "brotato_coach.dataset.DATASET_VERSION",
    "مكتبة_داتاسيت_ريكويريد_ويبون_KEYS": "brotato_coach.dataset._REQUIRED_WEAPON_KEYS",
    "مكتبة_داتاسيت_ويبون_TYPES": "brotato_coach.dataset._WEAPON_TYPES",
    "مكتبة_رونفيل_يريجولار_STAT_NAMES": "brotato_coach.runfile._IRREGULAR_STAT_NAMES",
    "مكتبة_سيرفير_ينستروكتيونس": "brotato_coach.server._INSTRUCTIONS",
    "مكتبة_كالك_GD_MIN_كولدون": "brotato_coach.calc.GD_MIN_COOLDOWN",
    "مكتبة_كالك_MELEE_BASE_ATK_دوراتيون": "brotato_coach.calc.MELEE_BASE_ATK_DURATION",
    "مكتبة_كالك_SHORT_BY_STAT_NAME": "brotato_coach.calc._SHORT_BY_STAT_NAME",
    "مكتبة_كالك_افتراضي_ينجاجيمينت_ديستانك": "brotato_coach.calc.DEFAULT_ENGAGEMENT_DISTANCE",
    "مكتبة_ورينتاتيون_بريمير": "brotato_coach.orientation.PRIMER",
}

IMPORT_MODULES = ['brotato_coach', 'brotato_coach.answers', 'brotato_coach.bestiary', 'brotato_coach.builders.achievements', 'brotato_coach.builders.characters', 'brotato_coach.builders.classifications', 'brotato_coach.builders.discover', 'brotato_coach.builders.enemies', 'brotato_coach.builders.items', 'brotato_coach.builders.localization', 'brotato_coach.builders.provenance', 'brotato_coach.builders.sets', 'brotato_coach.builders.timestamps', 'brotato_coach.builders.version', 'brotato_coach.builders.waves', 'brotato_coach.builders.weapons', 'brotato_coach.calc', 'brotato_coach.dataset', 'brotato_coach.evaluate', 'brotato_coach.orientation', 'brotato_coach.query', 'brotato_coach.runfile', 'brotato_coach.scene', 'brotato_coach.schemas', 'brotato_coach.server', 'brotato_coach.tres']
IMPORT_CHECK = r"(?<![\w.])(?:brotato_coach)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BROTATO_COACH_HELP = [
    "# brotato_coach - مكتبة brotato_coach للغة APL",
]

_BROTATO_COACH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _brotato_coach_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BROTATO_COACH_CONSTS:
        return BROTATO_COACH_CONSTS[word]
    if word in BROTATO_COACH_FUNCS:
        return BROTATO_COACH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BROTATO_COACH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BROTATO_COACH_TOKEN.sub(_brotato_coach_replace, text)
