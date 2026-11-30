rows = [
    " Pen | 2 ",
    "book|1",
    "",
    " PEN|3 ",
    " Book |4 ",
    "pencil|0",
]

def summarize(rows):
    totals = {}
    for row in rows:
        if row == "":
            continue
        name_text, qty_text = row.split("|")
        name_text = name_text.strip().lower()
        qty = int(qty_text)
        if name_text in totals:
            totals[name_text] = totals[name_text] + qty
        else:
            totals[name_text] = qty
    return totals

totals = summarize(rows)
parts = []

for item, qty in totals.items():
    parts.append(f"{item}={qty}")

print(", ".join(parts))
