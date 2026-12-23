from datetime import date
from peewee import fn
from models.history import Order
from models.usage import Usage


def category_totals(today=None):
    today = today or date.today()
    start = today.replace(day=1)  # 今月の1日
    if today.month == 12:
        end = date(today.year + 1, 1, 1)
    else:
        end = date(today.year, today.month + 1, 1)

    # 当月の履歴（Order）と内訳（Usage）を結合し、カテゴリーごとに金額を合計する
    rows = (
        Order.select(
            Usage.category.alias("category"),
            fn.SUM(Usage.price).alias("total"),
        )
        .join(Usage)
        .where(
            (Order.order_date >= start) &
            (Order.order_date < end)
        )
        .group_by(Usage.category)
        .order_by(fn.SUM(Usage.price).desc())
    )

    labels = []
    values = []
    for row in rows.dicts():
        labels.append(row["category"])
        values.append(int(round(row["total"] or 0)))

    return {"labels": labels, "values": values}