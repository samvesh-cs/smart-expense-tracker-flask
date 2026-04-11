from data import load_expenses, load_budget


def calculate_total():
    total = 0
    for exp in load_expenses():
        try:
            total += float(exp[0])
        except:
            pass
    return total


def category_wise():
    categories = {}

    for exp in load_expenses():
        try:
            cat = exp[1]
            amt = float(exp[0])

            categories[cat] = categories.get(cat, 0) + amt
        except:
            pass

    return categories


def highest_category(categories):
    if not categories:
        return None
    return max(categories, key=categories.get)


def budget_alert(total):
    budget = load_budget()

    if budget == 0:
        return "⚠ Budget not set"

    if total > budget:
        return "⚠ Budget Exceeded!"
    elif total > 0.8 * budget:
        return "⚠ Warning: Near Budget Limit"
    else:
        return "✔ Within Budget"