"""China commodity universe for the virtual-main basis tracker.

Every currently listed commodity future on SHFE, DCE, CZCE, INE, and GFEX.
Financial futures, options, the INE freight index, and suspended 晚籼稻 are
not included; see the README.

Contract multiplier and exchange minimum margin live in specs.py.

Expiry rules are weekday approximations of exchange last-trading-day
conventions. Statutory holidays are not removed; see README.
"""

from __future__ import annotations

# code, Chinese name, exchange, sector, expiry rule
# code is the display root (CZCE stays uppercase).
# Monthly-average contracts quote as {root}{yymm}F; see SYMBOL_SHAPE.
PRODUCTS = [
    # 黑色
    ("i", "铁矿石", "DCE", "黑色", "tenth"),
    ("j", "焦炭", "DCE", "黑色", "tenth"),
    ("jm", "焦煤", "DCE", "黑色", "tenth"),
    ("rb", "螺纹钢", "SHFE", "黑色", "d15"),
    ("hc", "热轧卷板", "SHFE", "黑色", "d15"),
    ("ss", "不锈钢", "SHFE", "黑色", "d15"),
    ("wr", "线材", "SHFE", "黑色", "d15"),
    ("SF", "硅铁", "CZCE", "黑色", "tenth"),
    ("SM", "锰硅", "CZCE", "黑色", "tenth"),
    ("ZC", "动力煤", "CZCE", "黑色", "tenth"),
    # 油脂油料
    ("m", "豆粕", "DCE", "油脂油料", "tenth"),
    ("y", "豆油", "DCE", "油脂油料", "tenth"),
    ("p", "棕榈油", "DCE", "油脂油料", "tenth"),
    ("OI", "菜油", "CZCE", "油脂油料", "tenth"),
    ("RM", "菜粕", "CZCE", "油脂油料", "tenth"),
    ("SO", "葵花籽油", "CZCE", "油脂油料", "tenth"),
    # 有色贵金属
    ("cu", "沪铜", "SHFE", "有色贵金属", "d15"),
    ("al", "沪铝", "SHFE", "有色贵金属", "d15"),
    ("zn", "沪锌", "SHFE", "有色贵金属", "d15"),
    ("pb", "沪铅", "SHFE", "有色贵金属", "d15"),
    ("ni", "沪镍", "SHFE", "有色贵金属", "d15"),
    ("sn", "沪锡", "SHFE", "有色贵金属", "d15"),
    ("ao", "氧化铝", "SHFE", "有色贵金属", "d15"),
    ("ad", "铸造铝合金", "SHFE", "有色贵金属", "d15"),
    ("bc", "国际铜", "INE", "有色贵金属", "d15"),
    ("au", "沪金", "SHFE", "有色贵金属", "d15"),
    ("ag", "沪银", "SHFE", "有色贵金属", "d15"),
    ("pt", "铂", "GFEX", "有色贵金属", "tenth"),
    ("pd", "钯", "GFEX", "有色贵金属", "tenth"),
    # 能源
    ("sc", "原油", "INE", "能源", "prev_eom"),
    ("fu", "燃料油", "SHFE", "能源", "prev_eom"),
    ("lu", "低硫燃料油", "INE", "能源", "prev_eom"),
    ("bu", "沥青", "SHFE", "能源", "d15"),
    ("pg", "液化石油气", "DCE", "能源", "last4"),
    # 化工
    ("TA", "PTA", "CZCE", "化工", "tenth"),
    ("MA", "甲醇", "CZCE", "化工", "tenth"),
    ("SA", "纯碱", "CZCE", "化工", "tenth"),
    ("FG", "玻璃", "CZCE", "化工", "tenth"),
    ("UR", "尿素", "CZCE", "化工", "tenth"),
    ("eg", "乙二醇", "DCE", "化工", "tenth"),
    ("l", "塑料", "DCE", "化工", "tenth"),
    ("v", "PVC", "DCE", "化工", "tenth"),
    ("pp", "聚丙烯", "DCE", "化工", "tenth"),
    ("ru", "橡胶", "SHFE", "化工", "d15"),
    ("br", "丁二烯橡胶", "SHFE", "化工", "d15"),
    ("nr", "20号胶", "INE", "化工", "d15"),
    ("eb", "苯乙烯", "DCE", "化工", "last4"),
    ("bz", "纯苯", "DCE", "化工", "last4"),
    ("PF", "短纤", "CZCE", "化工", "tenth"),
    ("PX", "对二甲苯", "CZCE", "化工", "tenth"),
    ("SH", "烧碱", "CZCE", "化工", "tenth"),
    ("PR", "瓶片", "CZCE", "化工", "tenth"),
    ("PL", "丙烯", "CZCE", "化工", "tenth"),
    ("sp", "纸浆", "SHFE", "化工", "d15"),
    ("op", "胶版印刷纸", "SHFE", "化工", "d15"),
    ("cm", "瓦楞原纸", "SHFE", "化工", "d15"),
    ("fb", "纤维板", "DCE", "化工", "tenth"),
    ("bb", "胶合板", "DCE", "化工", "tenth"),
    ("lg", "原木", "DCE", "化工", "last4"),
    ("lF", "塑料月均价", "DCE", "化工", "prev_eom"),
    ("vF", "PVC月均价", "DCE", "化工", "prev_eom"),
    ("ppF", "聚丙烯月均价", "DCE", "化工", "prev_eom"),
    # 农产品
    ("c", "玉米", "DCE", "农产品", "tenth"),
    ("cs", "玉米淀粉", "DCE", "农产品", "tenth"),
    ("a", "豆一", "DCE", "农产品", "tenth"),
    ("b", "豆二", "DCE", "农产品", "tenth"),
    ("CF", "棉花", "CZCE", "农产品", "tenth"),
    ("CY", "棉纱", "CZCE", "农产品", "tenth"),
    ("SR", "白糖", "CZCE", "农产品", "tenth"),
    ("AP", "苹果", "CZCE", "农产品", "tenth"),
    ("CJ", "红枣", "CZCE", "农产品", "tenth"),
    ("PK", "花生", "CZCE", "农产品", "tenth"),
    ("jd", "鸡蛋", "DCE", "农产品", "last4"),
    ("lh", "生猪", "DCE", "农产品", "last4"),
    ("rr", "粳米", "DCE", "农产品", "tenth"),
    ("WH", "强麦", "CZCE", "农产品", "tenth"),
    ("PM", "普麦", "CZCE", "农产品", "tenth"),
    ("RI", "早籼稻", "CZCE", "农产品", "tenth"),
    ("JR", "粳稻", "CZCE", "农产品", "tenth"),
    ("RS", "菜籽", "CZCE", "农产品", "tenth"),
    # 新能源
    ("lc", "碳酸锂", "GFEX", "新能源", "tenth"),
    ("si", "工业硅", "GFEX", "新能源", "tenth"),
    ("ps", "多晶硅", "GFEX", "新能源", "tenth"),
    ("li", "氢氧化锂", "GFEX", "新能源", "tenth"),
]

# Display code -> (sina root, suffix). Monthly-average quotes are l2702F.
SYMBOL_SHAPE = {
    "lF": ("l", "F"),
    "vF": ("v", "F"),
    "ppF": ("pp", "F"),
}

EXCHANGE_NAME = {
    "DCE": "大商所",
    "SHFE": "上期所",
    "CZCE": "郑商所",
    "INE": "能源中心",
    "GFEX": "广期所",
}

SECTORS = ["黑色", "油脂油料", "有色贵金属", "能源", "化工", "农产品", "新能源"]

# History fetch span. The percentile window is the trailing 3 calendar years;
# contracts listed before the window still have to be loaded so the early
# window has a leader.
HISTORY_START = (2022, 9)
HISTORY_END_MONTHS_AHEAD = 15
SERIES_MIN_DATE = (2023, 1, 1)


def expand(row: tuple) -> dict:
    code, name, exchange, sector, rule = row[:5]
    root, suffix = SYMBOL_SHAPE.get(code, (code, ""))
    return {
        "code": code,
        "name": name,
        "exchange": exchange,
        "sector": sector,
        "rule": rule,
        "root": root,
        "suffix": suffix,
    }
