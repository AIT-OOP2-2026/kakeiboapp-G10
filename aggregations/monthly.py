from datetime import date
from peewee import fn
from models.history import Order
from models.usage import Usage


def month_list(months=12, today=None):
    """今月を含めて、さかのぼって months か月分の (年, 月) のリストを古い順で返す"""
    today = today or date.today()
    year, month = today.year, today.month
    result = []
    for _ in range(months):
        result.append((year, month))
        month -= 1
        if month == 0:
            year, month = year - 1, 12
    return list(reversed(result))


def monthly_totals(months=12, today=None):
    """過去 months か月の、月ごとの利用金額の合計を返す

    戻り値の例:
        {"labels": ["2026-01", ..., "2026-12"], "totals": [0, ..., 12000]}
    履歴がない月は 0 円にする。
    """
    targets = month_list(months, today)
    start = date(targets[0][0], targets[0][1], 1)  # 集計を始める月の1日

    # 履歴（Order）と内訳（Usage）を結合し、「年-月」ごとに金額を合計する
    month_key = fn.strftime("%Y-%m", Order.order_date)
    rows = (
        Order.select(month_key.alias("month"), fn.SUM(Usage.price).alias("total"))
        .join(Usage)
        .where(Order.order_date >= start)
        .group_by(month_key)
    )
    sums = {row.month: int(round(row.total or 0)) for row in rows}  # 円単位に丸める

    labels = [f"{y}-{m:02d}" for y, m in targets]
    totals = [sums.get(label, 0) for label in labels]
    return {"labels": labels, "totals": totals}