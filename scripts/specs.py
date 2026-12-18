"""Contract multiplier and the exchange's ordinary-month minimum margin.

``margin_rate`` is the speculative rate the exchange is actually charging on a
non-delivery month (the lowest such rate when near months are temporarily
higher). It is not the lower percentage often printed in the original contract
text, and it is not the futures-company rate. Sources and the as-of date are
in the README.

Notional and minimum margin are in CNY. Crude oil (sc) is quoted in yuan per
barrel on INE, not US dollars.
"""

from __future__ import annotations

# Wide grid dated 20261218, published 2026-12-17, for the 2026-12-18 session.
# Ordinary-month rates of the original 35 products match the 2026-10-12 review.
# SO, the three monthly-average futures, and corrugated paper are footnoted in the README.
MARGIN_AS_OF = "2026-12-18"
MARGIN_PUBLISHED = "2026-12-17"

# code, multiplier, unit, quote unit, ordinary-month exchange speculative rate
# Eggs quote per 500kg; one lot is 5 tons = 10 quote units, so the multiplier is 10.
_ROWS = [
    ("i", 100, "吨", "元/吨", 0.08),
    ("j", 100, "吨", "元/吨", 0.12),
    ("jm", 60, "吨", "元/吨", 0.12),
    ("rb", 10, "吨", "元/吨", 0.07),
    ("hc", 10, "吨", "元/吨", 0.07),
    ("ss", 5, "吨", "元/吨", 0.07),
    ("wr", 10, "吨", "元/吨", 0.12),
    ("SF", 5, "吨", "元/吨", 0.07),
    ("SM", 5, "吨", "元/吨", 0.07),
    ("ZC", 100, "吨", "元/吨", 0.50),
    ("m", 10, "吨", "元/吨", 0.07),
    ("y", 10, "吨", "元/吨", 0.07),
    ("p", 10, "吨", "元/吨", 0.08),
    ("OI", 10, "吨", "元/吨", 0.07),
    ("RM", 10, "吨", "元/吨", 0.07),
    ("SO", 20, "吨", "元/吨", 0.08),
    ("cu", 5, "吨", "元/吨", 0.09),
    ("al", 5, "吨", "元/吨", 0.09),
    ("zn", 5, "吨", "元/吨", 0.09),
    ("pb", 5, "吨", "元/吨", 0.09),
    ("ni", 1, "吨", "元/吨", 0.10),
    ("sn", 1, "吨", "元/吨", 0.13),
    ("ao", 20, "吨", "元/吨", 0.09),
    ("ad", 10, "吨", "元/吨", 0.07),
    ("bc", 5, "吨", "元/吨", 0.09),
    ("au", 1000, "克", "元/克", 0.16),
    ("ag", 15, "千克", "元/千克", 0.16),
    ("pt", 1000, "克", "元/克", 0.14),
    ("pd", 1000, "克", "元/克", 0.14),
    ("sc", 1000, "桶", "元/桶", 0.16),
    ("fu", 10, "吨", "元/吨", 0.16),
    ("lu", 10, "吨", "元/吨", 0.16),
    ("bu", 10, "吨", "元/吨", 0.12),
    ("pg", 20, "吨", "元/吨", 0.07),
    ("TA", 5, "吨", "元/吨", 0.07),
    ("MA", 10, "吨", "元/吨", 0.07),
    ("SA", 20, "吨", "元/吨", 0.08),
    ("FG", 20, "吨", "元/吨", 0.09),
    ("UR", 20, "吨", "元/吨", 0.08),
    ("eg", 10, "吨", "元/吨", 0.07),
    ("l", 5, "吨", "元/吨", 0.07),
    ("v", 5, "吨", "元/吨", 0.07),
    ("pp", 5, "吨", "元/吨", 0.07),
    ("ru", 10, "吨", "元/吨", 0.09),
    ("br", 5, "吨", "元/吨", 0.12),
    ("nr", 10, "吨", "元/吨", 0.09),
    ("eb", 5, "吨", "元/吨", 0.07),
    ("bz", 30, "吨", "元/吨", 0.07),
    ("PF", 5, "吨", "元/吨", 0.07),
    ("PX", 5, "吨", "元/吨", 0.07),
    ("SH", 30, "吨", "元/吨", 0.08),
    ("PR", 15, "吨", "元/吨", 0.07),
    ("PL", 20, "吨", "元/吨", 0.07),
    ("sp", 10, "吨", "元/吨", 0.07),
    ("op", 40, "吨", "元/吨", 0.07),
    ("cm", 60, "吨", "元/吨", 0.08),
    ("fb", 10, "立方米", "元/立方米", 0.08),
    ("bb", 500, "张", "元/张", 0.08),
    ("lg", 90, "立方米", "元/立方米", 0.06),
    ("lF", 5, "吨", "元/吨", 0.07),
    ("vF", 5, "吨", "元/吨", 0.07),
    ("ppF", 5, "吨", "元/吨", 0.07),
    ("c", 10, "吨", "元/吨", 0.07),
    ("cs", 10, "吨", "元/吨", 0.06),
    ("a", 10, "吨", "元/吨", 0.07),
    ("b", 10, "吨", "元/吨", 0.07),
    ("CF", 5, "吨", "元/吨", 0.07),
    ("CY", 5, "吨", "元/吨", 0.05),
    ("SR", 10, "吨", "元/吨", 0.06),
    ("AP", 10, "吨", "元/吨", 0.09),
    ("CJ", 5, "吨", "元/吨", 0.08),
    ("PK", 5, "吨", "元/吨", 0.07),
    ("jd", 10, "500千克", "元/500千克", 0.07),
    ("lh", 16, "吨", "元/吨", 0.08),
    ("rr", 10, "吨", "元/吨", 0.06),
    ("WH", 20, "吨", "元/吨", 0.15),
    ("PM", 50, "吨", "元/吨", 0.15),
    ("RI", 20, "吨", "元/吨", 0.15),
    ("JR", 20, "吨", "元/吨", 0.15),
    ("RS", 10, "吨", "元/吨", 0.08),
    ("lc", 1, "吨", "元/吨", 0.15),
    ("si", 5, "吨", "元/吨", 0.10),
    ("ps", 3, "吨", "元/吨", 0.13),
    ("li", 1, "吨", "元/吨", 0.11),
]

QUOTE_NOTE = {
    "sc": "原油在能源中心以人民币元/桶报价，不是美元。",
    "jd": "鸡蛋报价是元/500千克。1 手 = 5 吨 = 10 个报价单位，面值 = 最新价 × 10。",
}

DISPLAY_LABEL = {
    "jd": "10×500千克/手",
}

BY_CODE = {}
for code, multiplier, unit, quote_unit, margin_rate in _ROWS:
    row = {
        "multiplier": multiplier,
        "unit": unit,
        "quote_unit": quote_unit,
        "margin_rate": margin_rate,
    }
    if code in DISPLAY_LABEL:
        row["display_label"] = DISPLAY_LABEL[code]
    BY_CODE[code] = row


def get(code: str) -> dict:
    try:
        return BY_CODE[code]
    except KeyError as exc:
        raise KeyError(f"no contract spec for {code}") from exc


def label(spec: dict) -> str:
    custom = spec.get("display_label")
    if custom:
        return custom
    multiplier = spec["multiplier"]
    text = str(int(multiplier)) if float(multiplier).is_integer() else str(multiplier)
    return f"{text}{spec['unit']}/手"


def notional(price, spec: dict):
    if price is None:
        return None
    return round(float(price) * float(spec["multiplier"]), 2)


def margin_amount(price, spec: dict):
    value = notional(price, spec)
    if value is None:
        return None
    return round(value * float(spec["margin_rate"]), 2)


def _stamp_leg(leg, spec: dict) -> None:
    if not isinstance(leg, dict) or leg.get("price") is None:
        return
    leg["notional"] = notional(leg["price"], spec)
    leg["margin_min"] = margin_amount(leg["price"], spec)


def apply(snap: dict) -> dict:
    """Attach multiplier, rate, main-leg notional and minimum margin."""
    spec = get(snap["code"])
    snap["multiplier"] = spec["multiplier"]
    snap["multiplier_unit"] = spec["unit"]
    snap["multiplier_text"] = label(spec)
    snap["quote_unit"] = spec["quote_unit"]
    snap["currency"] = "CNY"
    note = QUOTE_NOTE.get(snap["code"])
    if note:
        snap["quote_note"] = note
    snap["margin_rate"] = spec["margin_rate"]
    snap["margin_as_of"] = MARGIN_AS_OF
    snap["margin_scope"] = "ordinary_month"
    virtual = snap.get("virtual")
    price = virtual.get("price") if isinstance(virtual, dict) else None
    snap["notional"] = notional(price, spec)
    snap["margin_min"] = margin_amount(price, spec)
    for key in ("virtual", "spot_proxy", "far"):
        _stamp_leg(snap.get(key), spec)
    for term in snap.get("terms") or []:
        _stamp_leg(term, spec)
    return snap


def methodology_fields() -> dict:
    return {
        "multiplier": "合约乘数是交易所交易单位，例如铁矿石 100 吨/手、沪金 1000 克/手、原油 1000 桶/手。",
        "notional": "面值 = 最新价 × 乘数，单位人民币。总览的面值用主力最新价。原油 sc 的报价是元/桶，不是美元。",
        "margin_min": (
            "最低保证金 = 面值 × 交易所普通月份最低投机保证金比例。"
            f"比例是静态表，截至 {MARGIN_AS_OF}（{MARGIN_PUBLISHED} 公布的下一交易日交易所保证金，取非交割月里的最低一档）。"
            "这是交易所下限，期货公司通常再加收。交割月和部分近月比例更高，本页不按合约月份切换。"
        ),
        "margin_as_of": MARGIN_AS_OF,
        "currency": "面值与保证金均为人民币。原油 sc 报价单位是元/桶；鸡蛋 jd 是元/500千克，1 手按 10 个报价单位计。",
    }
