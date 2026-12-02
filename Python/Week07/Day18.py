total = 0

with open("Python/Week07/expense_practice_raw.txt", "r", encoding="utf-8") as f:
    with open("Python/Week07/expense_practice_clean.txt", "w", encoding="utf-8") as g:
        for line in f:
            line = line.strip()
            if line == "":
                continue

            item, amount = line.split(',')
            item = item.strip().lower()
            amount = int(amount.strip())
            total += amount

            g.write(f"{item},{amount}\n")
        g.write(f"{total}")


items = []

with open("Python/Week07/expense_practice_clean.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        try:
            item, amount = line.split(',')
        except ValueError as e:
            continue

        items.append(item)

print(items)