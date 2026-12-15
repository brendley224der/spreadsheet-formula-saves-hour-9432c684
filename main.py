"""One Spreadsheet Formula That Saves an Hour.

Writes a 974-character guide (under the 1000-character cap) to
/output/entry.txt: one Google Sheets QUERY formula that builds a
ranked monthly category summary, with a worked example table, a
when-to-use line, and an error checklist. Pure standard library,
fully deterministic: the same text on every run.

Example check: Food 80 + 20 = 100, so the spilled result ranks
Rent 1200, Travel 300, Food 100.
"""

import os

ENTRY = """THE ONE-FORMULA MONTHLY SUMMARY (Google Sheets)
Paste in E1; never drag, pivot, or re-sort again:
=QUERY(A2:C,"select B,sum(C) where B is not null group by B order by sum(C) desc label B 'Category',sum(C) 'Total'",0)

Example (A=Date, B=Category, C=Amount):
2026-12-01 | Rent | 1200
2026-12-02 | Food | 80
2026-12-03 | Food | 20
2026-12-04 | Travel | 300
It spills from E1:
Category | Total
Rent | 1200
Travel | 300
Food | 100

When to use: every month-end close. Append rows in A:C and ranked category totals rebuild themselves, replacing a pivot table plus a SUMIF and sort per category.

Error checklist:
- Wrong range: start at A2:C (open-ended, so new rows count); A1:C adds the header as a category.
- Text-as-numbers: C must hold real numbers, not "$80" text, or sums miss rows; strip $/commas, then Format > Number.
- Empty cells: blank-B rows are excluded by design; give every amount a category.
- #REF!: clear cells right of and below E1 so the result can spill.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    # Worked-example arithmetic, checked on every run so the guide
    # can never drift from the numbers it claims the formula spills.
    totals = {"Rent": 1200, "Food": 80 + 20, "Travel": 300}
    ranked = sorted(totals.items(), key=lambda kv: -kv[1])
    assert ranked == [("Rent", 1200), ("Travel", 300), ("Food", 100)]
    for name, total in ranked:
        assert f"{name} | {total}" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
