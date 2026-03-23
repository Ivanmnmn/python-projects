def create_spend_chart(categories):
    # Calculate total spent per category (only withdrawals)
    spent = []
    for cat in categories:
        withdraw_sum = sum(-x['amount'] for x in cat.ledger if x['amount'] < 0)
        spent.append(withdraw_sum)

    total_spent = sum(spent)

    # Percentages rounded down to nearest 10 (using integer arithmetic to avoid floating errors)
    percentages = []
    if total_spent == 0:
        percentages = [0] * len(categories)
    else:
        for s in spent:
            percent = (s * 100) // total_spent          # 0–100
            percentages.append((percent // 10) * 10)    # round down to 10

    # Build the chart lines
    lines = ["Percentage spent by category"]

    # Bars from 100% down to 0%
    for row in range(10, -1, -1):
        line = f"{row*10:3d}|"               # left column with pipe
        line += " "                           # one space after pipe before first bar
        for p in percentages:
            line += "o  " if p >= row * 10 else "   "
        lines.append(line)

    # Horizontal line (dashes)
    dash_count = 1 + 3 * len(categories)      # one leading dash + three per category
    lines.append("    " + "-" * dash_count)

    # Category names printed vertically
    max_name_len = max(len(cat.name) for cat in categories)
    for i in range(max_name_len):
        line = "     "                         # five leading spaces (pipe + one space)
        for cat in categories:
            ch = cat.name[i] if i < len(cat.name) else " "
            line += f"{ch}  "
        lines.append(line)

    return "\n".join(lines)

