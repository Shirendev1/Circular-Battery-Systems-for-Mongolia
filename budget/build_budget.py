"""Build the pilot budget from budget-lines.csv.

Writes budget/README.md and prints the summary tables used in
proposals/battery-diagnostics-lab-pilot-{mn,en}.md section 12.
Run: python3 budget/build_budget.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent
USD_RATE = 3600          # MNT per USD (Dec 2026, rounded)
SOCIAL_INSURANCE = 0.125  # employer share, to be confirmed
CONTINGENCY = 0.10

CATS = {
    1: ("Суурь судалгаа, техник-эдийн засгийн нарийвчилсан үнэлгээ", "Baseline research, detailed technical-economic assessment"),
    2: ("Зураг төсөл, зөвшөөрөл, хууль/аюулгүй ажиллагааны зөвлөгөө", "Design, permitting, legal/safety consulting"),
    3: ("Байр, засвар, инженерийн дэд бүтэц", "Facility, renovation, engineering infrastructure"),
    4: ("Аюулгүй хадгалалт, галын ба хяналтын систем", "Safe storage, fire and monitoring systems"),
    5: ("Оношилгоо, хэмжилтийн тоног төхөөрөмж", "Diagnostic and measurement equipment"),
    6: ("IT, QR, өгөгдлийн сан, кибер хамгаалалт", "IT, QR, database, cybersecurity"),
    7: ("PPE, савлагаа, тээвэрлэлт, хэрэглэгдэхүүн", "PPE, packaging, transport, consumables"),
    8: ("Хүний нөөц, сургалт, мэргэжлийн үйлчилгээ", "Human resources, training, professional services"),
    9: ("Харилцаа, оролцогч тал, материал", "Communications, stakeholder engagement, materials"),
    10: ("Хяналт-шинжилгээ, аудит, даатгал", "Monitoring, audit, insurance"),
}


def load():
    rows = list(csv.DictReader(open(HERE / "budget-lines.csv", encoding="utf-8")))
    for r in rows:
        r["category"] = int(r["category"])
        r["qty"] = float(r["qty"])
        r["unit_cost_mnt"] = float(r["unit_cost_mnt"])
        r["total"] = r["qty"] * r["unit_cost_mnt"]
    salaries = sum(r["total"] for r in rows if r["unit_en"] == "person-month")
    for r in rows:
        if r["unit_en"] == "%":
            r["qty"], r["unit_cost_mnt"] = SOCIAL_INSURANCE * 100, salaries / 100
            r["total"] = salaries * SOCIAL_INSURANCE
    return rows


def m(x):  # millions of MNT
    return f"{x / 1e6:,.1f}"


def usd(x):
    return f"{x / USD_RATE:,.0f}"


def qty(q):
    return f"{q:g}"


def summary(rows, lang):
    i = 0 if lang == "mn" else 1
    sub = {c: sum(r["total"] for r in rows if r["category"] == c) for c in CATS}
    direct = sum(sub.values())
    cont = direct * CONTINGENCY
    total = direct + cont
    if lang == "mn":
        head = "| **№** | **Төсвийн бүлэг** | **Сая ₮** | **USD** | **Хувь** |\n|---|---|---:|---:|---:|"
        crow = f"| 11 | Нөөц зардал ({CONTINGENCY:.0%}) | {m(cont)} | {usd(cont)} | {cont / total:.1%} |"
        trow = f"| | **НИЙТ** | **{m(total)}** | **{usd(total)}** | 100% |"
    else:
        head = "| **No.** | **Budget Category** | **MNT million** | **USD** | **Share** |\n|---|---|---:|---:|---:|"
        crow = f"| 11 | Contingency ({CONTINGENCY:.0%}) | {m(cont)} | {usd(cont)} | {cont / total:.1%} |"
        trow = f"| | **TOTAL** | **{m(total)}** | **{usd(total)}** | 100% |"
    lines = [head]
    for c, names in CATS.items():
        lines.append(f"| {c} | {names[i]} | {m(sub[c])} | {usd(sub[c])} | {sub[c] / total:.1%} |")
    lines += [crow, trow]
    return "\n".join(lines), total


def detail(rows, lang):
    i = 0 if lang == "mn" else 1
    k = "_mn" if lang == "mn" else "_en"
    out = []
    for c, names in CATS.items():
        out.append(f"\n### {c}. {names[i]}\n")
        if lang == "mn":
            out.append("| Зүйл | Нэгж | Тоо | Нэгж үнэ (₮) | Дүн (сая ₮) | Үндэслэл |\n|---|---|---:|---:|---:|---|")
        else:
            out.append("| Item | Unit | Qty | Unit cost (MNT) | Total (MNT m) | Basis |\n|---|---|---:|---:|---:|---|")
        for r in rows:
            if r["category"] == c:
                out.append(f"| {r['item' + k]} | {r['unit' + k]} | {qty(r['qty'])} | {r['unit_cost_mnt']:,.0f} | {m(r['total'])} | {r['source' + k]} |")
    return "\n".join(out)


def main():
    rows = load()
    mn, total = summary(rows, "mn")
    en, _ = summary(rows, "en")
    readme = f"""# Пилот лабораторийн төсвийн урьдчилсан тооцоо / Preliminary Pilot Budget

**Төлөв:** Урьдчилсан тооцоо (v0.1, 2026 оны 12 сар). Нийлүүлэгчийн үнийн санал авсны дараа шинэчилнэ.
**Status:** Preliminary estimate (v0.1, December 2026). To be updated once supplier quotes are received.

Төсөл: [Батарейн оношилгооны лабораторийн пилот (18 сар)](../proposals/battery-diagnostics-lab-pilot-mn.md)

## Үндсэн таамаглал / Key assumptions

| Таамаглал | Утга | Тайлбар |
|---|---|---|
| Ханш / Exchange rate | 1 USD = {USD_RATE:,} ₮ | 2026 оны 12-р сарын зах зээлийн ханшийг тойруулсан |
| Хугацаа / Duration | 18 сар | Байр, ашиглалтын зардал 4–18 сард |
| Ажил олгогчийн НДШ / Employer social insurance | {SOCIAL_INSURANCE:.1%} | Салбарын ангиллаар баталгаажуулна |
| Нөөц зардал / Contingency | {CONTINGENCY:.0%} | Шууд зардлаас |
| Цалин / Salaries | 2.8–5.0 сая ₮/сар | Улсын дундаж ≈ 2.9 сая ₮/сар (2026); мэргэжлийн инженерт өндөр |
| Байр / Premises | 150 м² агуулах | Хүлээн авах, карантин, оношилгоо, хадгалах бүс |

Тоо бүр нь [budget-lines.csv](budget-lines.csv) файлд мөр бүрээр бичигдсэн. Нэг тоо өөрчлөхөд CSV-г засаад `python3 budget/build_budget.py` ажиллуулбал энэ хуудас дахин бодогдоно.

## Нэгтгэл (Монгол)

{mn}

## Summary (English)

{en}

## Зардлыг бууруулах боломж / Ways to reduce the cost

- Байрыг түнш байгууллага (их сургууль, хог хаягдлын оператор) мөнгөн бус хувь нэмрээр өгвөл ≈ 56 сая ₮ хэмнэнэ.
- Battery cycler-ийг их сургуулийн лабораторитой хамтран ашиглавал ≈ 90 сая ₮ хэмнэнэ.
- Тоног төхөөрөмжийн нийлүүлэгчээс in-kind дэмжлэг (сургалт, калибровк) авах.
- Импортлогчид EPR-д бэлтгэх хамтын санхүүжилтээр тээвэр, савлагааны зардлыг хуваах.

## Дэлгэрэнгүй / Line items (MN)
{detail(rows, "mn")}

## Line items (EN)
{detail(rows, "en")}

---
*Эх сурвалж: цалингийн дундаж — ҮСХ (wagecentre.com-оор дамжуулан); ханш — зах зээлийн ханш, 2026-12. Тоног төхөөрөмжийн үнэ нь олон улсын жишиг үнэ бөгөөд гурван үнийн саналаар баталгаажуулна.*
"""
    (HERE / "README.md").write_text(readme, encoding="utf-8")
    print(mn)
    print()
    print(en)
    print(f"\nTOTAL {total:,.0f} MNT = {total / USD_RATE:,.0f} USD")


if __name__ == "__main__":
    main()
