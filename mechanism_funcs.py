"""مولّد تلقائياً — مكتبة mechanism لـ APL.

مكتبة mechanism للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mechanism، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MECHANISM_FUNCS = {
    "ميتشانيسم_جيرس_سبور_جير": "mechanism.gears.SpurGear",
    "ميتشانيسم_جيرس_سبور_جير_بلوت": "mechanism.gears.SpurGear.plot",
    "ميتشانيسم_جيرس_سبور_جير_روندون": "mechanism.gears.SpurGear.rundown",
    "ميتشانيسم_جيرس_سبور_جير_ساف_كورديناتيس": "mechanism.gears.SpurGear.save_coordinates",
    "ميتشانيسم_داتافرام_اقرأ_كسف": "mechanism.dataframe.read_csv",
    "ميتشانيسم_داتافرام_اوجمينت": "mechanism.dataframe.augment",
    "ميتشانيسم_داتافرام_برينت_ماتريكس": "mechanism.dataframe.print_matrix",
    "ميتشانيسم_داتافرام_بيانات": "mechanism.dataframe.Data",
    "ميتشانيسم_داتافرام_بيانات_اكتب_إلى_كسف": "mechanism.dataframe.Data.write_to_csv",
    "ميتشانيسم_داتافرام_بيانات_برينت": "mechanism.dataframe.Data.print",
    "ميتشانيسم_فيكتورس_اكسيليراتيون": "mechanism.vectors.Acceleration",
    "ميتشانيسم_فيكتورس_بوسيتيون": "mechanism.vectors.Position",
    "ميتشانيسم_فيكتورس_فيكتور": "mechanism.vectors.Vector",
    "ميتشانيسم_فيكتورس_فيكتور_أساس": "mechanism.vectors.VectorBase",
    "ميتشانيسم_فيكتورس_فيلوسيتي": "mechanism.vectors.Velocity",
    "ميتشانيسم_كامس_رولير_فولوير": "mechanism.cams.RollerFollower",
    "ميتشانيسم_كامس_رولير_فولوير_بلوت": "mechanism.cams.RollerFollower.plot",
    "ميتشانيسم_كامس_رولير_فولوير_جلب_باوندس": "mechanism.cams.RollerFollower.get_bounds",
    "ميتشانيسم_كامس_سيكلويدال": "mechanism.cams.Cycloidal",
    "ميتشانيسم_كامس_سيكلويدال_ف": "mechanism.cams.Cycloidal.f",
    "ميتشانيسم_كامس_سيكلويدال_ف_2": "mechanism.cams.Cycloidal.f_",
    "ميتشانيسم_كامس_سيكلويدال_ف_3": "mechanism.cams.Cycloidal.f__",
    "ميتشانيسم_كامس_سيكلويدال_ف_4": "mechanism.cams.Cycloidal.f___",
    "ميتشانيسم_كامس_فلات_فولوير": "mechanism.cams.FlatFollower",
    "ميتشانيسم_كامس_فلات_فولوير_بلوت": "mechanism.cams.FlatFollower.plot",
    "ميتشانيسم_كامس_فلات_فولوير_جلب_باوندس": "mechanism.cams.FlatFollower.get_bounds",
    "ميتشانيسم_كامس_كام": "mechanism.cams.Cam",
    "ميتشانيسم_كامس_كام_بروفيل": "mechanism.cams.Cam.profile",
    "ميتشانيسم_كامس_كام_بلوت": "mechanism.cams.Cam.plot",
    "ميتشانيسم_كامس_كام_جلب_أساس_سيركل": "mechanism.cams.Cam.get_base_circle",
    "ميتشانيسم_كامس_كام_جلب_انيماتيون": "mechanism.cams.Cam.get_animation",
    "ميتشانيسم_كامس_كام_ساف_كورديناتيس": "mechanism.cams.Cam.save_coordinates",
    "ميتشانيسم_كامس_كام_سفاج": "mechanism.cams.Cam.svaj",
    "ميتشانيسم_كامس_موتيون": "mechanism.cams.Motion",
    "ميتشانيسم_كامس_موتيون_جلب_بروفيل": "mechanism.cams.Motion.get_profile",
    "ميتشانيسم_كامس_موتيون_ف": "mechanism.cams.Motion.f",
    "ميتشانيسم_كامس_موتيون_ف_2": "mechanism.cams.Motion.f_",
    "ميتشانيسم_كامس_موتيون_ف_3": "mechanism.cams.Motion.f__",
    "ميتشانيسم_كامس_موتيون_ف_4": "mechanism.cams.Motion.f___",
    "ميتشانيسم_كامس_نيف": "mechanism.cams.Naive",
    "ميتشانيسم_كامس_نيف_ف": "mechanism.cams.Naive.f",
    "ميتشانيسم_كامس_نيف_ف_2": "mechanism.cams.Naive.f_",
    "ميتشانيسم_كامس_نيف_ف_3": "mechanism.cams.Naive.f__",
    "ميتشانيسم_كامس_نيف_ف_4": "mechanism.cams.Naive.f___",
    "ميتشانيسم_كامس_هارمونيك": "mechanism.cams.Harmonic",
    "ميتشانيسم_كامس_هارمونيك_ف": "mechanism.cams.Harmonic.f",
    "ميتشانيسم_كامس_هارمونيك_ف_2": "mechanism.cams.Harmonic.f_",
    "ميتشانيسم_كامس_هارمونيك_ف_3": "mechanism.cams.Harmonic.f__",
    "ميتشانيسم_كامس_هارمونيك_ف_4": "mechanism.cams.Harmonic.f___",
    "ميتشانيسم_ميتشانيسم_جلب_جوينتس": "mechanism.mechanism.get_joints",
    "ميتشانيسم_ميتشانيسم_جلب_مجموع": "mechanism.mechanism.get_sum",
    "ميتشانيسم_ميتشانيسم_جوينت": "mechanism.mechanism.Joint",
    "ميتشانيسم_ميتشانيسم_ميتشانيسم": "mechanism.mechanism.Mechanism",
    "ميتشانيسم_ميتشانيسم_ميتشانيسم_استثناء": "mechanism.mechanism.Mechanism.exclude",
    "ميتشانيسم_ميتشانيسم_ميتشانيسم_امسح_جوينتس": "mechanism.mechanism.Mechanism.clear_joints",
    "ميتشانيسم_ميتشانيسم_ميتشانيسم_بلوت": "mechanism.mechanism.Mechanism.plot",
    "ميتشانيسم_ميتشانيسم_ميتشانيسم_تابليس": "mechanism.mechanism.Mechanism.tables",
    "ميتشانيسم_ميتشانيسم_ميتشانيسم_تيست": "mechanism.mechanism.Mechanism.test",
    "ميتشانيسم_ميتشانيسم_ميتشانيسم_جلب_انيماتيون": "mechanism.mechanism.Mechanism.get_animation",
    "ميتشانيسم_ميتشانيسم_ميتشانيسم_جلب_باوندس": "mechanism.mechanism.Mechanism.get_bounds",
    "ميتشانيسم_ميتشانيسم_ميتشانيسم_كالكولات": "mechanism.mechanism.Mechanism.calculate",
    "ميتشانيسم_ميتشانيسم_ميتشانيسم_كرر": "mechanism.mechanism.Mechanism.iterate",
}

MECHANISM_CONSTS = {
    "ميتشانيسم_THIS_DIR": "mechanism.THIS_DIR",
    "ميتشانيسم_جيرس_ابيرانك": "mechanism.gears.APPEARANCE",
    "ميتشانيسم_فيكتورس_THIS_DIR": "mechanism.vectors.THIS_DIR",
    "ميتشانيسم_فيكتورس_ابيرانك": "mechanism.vectors.APPEARANCE",
    "ميتشانيسم_كامس_ابيرانك": "mechanism.cams.APPEARANCE",
    "ميتشانيسم_ميتشانيسم_ابيرانك": "mechanism.mechanism.APPEARANCE",
}

IMPORT_MODULES = ['mechanism', 'mechanism.cams', 'mechanism.dataframe', 'mechanism.gears', 'mechanism.mechanism', 'mechanism.vectors']
IMPORT_CHECK = r"(?<![\w.])(?:mechanism)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MECHANISM_HELP = [
    "# mechanism - مكتبة mechanism للغة APL",
]

_MECHANISM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mechanism_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MECHANISM_CONSTS:
        return MECHANISM_CONSTS[word]
    if word in MECHANISM_FUNCS:
        return MECHANISM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MECHANISM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MECHANISM_TOKEN.sub(_mechanism_replace, text)
