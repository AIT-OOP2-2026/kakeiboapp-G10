
from datetime import date
from peewee import fn
from models import db, User, Usage, Order


# 続柄の対応表
position_map = {
    1: "父",
    2: "母",
    3: "姉",
    4: "弟"
}


def get_position_label(position):

    # 日本語で登録されている場合
    if position in ["父", "母", "姉", "弟"]:
        return position

    # 数字または数字文字列で登録されている場合
    try:
        return position_map.get(int(position), "その他")
    except (ValueError, TypeError):
        return "その他"


def get_monthly_spending():

    today = date.today()
    start_date = today.replace(day=1)

    if today.month == 12:
        end_date = date(today.year + 1, 1, 1)
    else:
        end_date = date(today.year, today.month + 1, 1)

    members = {}

    with db.connection_context():

        # 家族メンバーを取得
        users = User.select().order_by(User.id)

        for user in users:

            position = get_position_label(user.position)

            members[user.id] = {
                "name": user.name,
                "position": position,
                "amounts": {}
            }

        # 当月の支出を集計
        query = (
            Order
            .select(
                User.id.alias("user_id"),
                Usage.payment.alias("payment"),
                fn.SUM(Usage.price).alias("total")
            )
            .join(User)
            .switch(Order)
            .join(Usage)
            .where(
                (Order.order_date >= start_date) &
                (Order.order_date < end_date)
            )
            .group_by(
                User.id,
                Usage.payment
            )
            .order_by(
                Usage.payment,
                User.id
            )
        )

        payments = []

        for row in query.dicts():

            user_id = row["user_id"]
            payment = row["payment"]
            total = float(row["total"] or 0)

            if payment not in payments:
                payments.append(payment)

            if user_id in members:
                members[user_id]["amounts"][payment] = total

    # グラフのラベル
    labels = []

    for member in members.values():
        labels.append(
            f'{member["name"]}({member["position"]})'
        )

    # 支払い方法ごとのデータセット
    datasets = []

    for payment in payments:

        data = []

        for member in members.values():
            amount = member["amounts"].get(payment, 0)
            data.append(amount)

        datasets.append({
            "label": payment,
            "data": data
        })

    return {
        "labels": labels,
        "datasets": datasets
    }
