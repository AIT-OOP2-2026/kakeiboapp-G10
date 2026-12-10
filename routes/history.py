from flask import Blueprint, render_template, request, redirect, url_for
from models import Order, User, Product
from datetime import date

# Blueprintの作成（名前とURLはサンプルのまま。トップページのリンクもそのまま使える）
order_bp = Blueprint("order", __name__, url_prefix="/orders")


def parse_date(value):
    """フォームの日付（YYYY-MM-DD）を date に変換する。空や不正なら今日にする"""
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        return date.today()


@order_bp.route("/")
def list():
    users = User.select()

    # ?user=2 なら個人、指定なしなら家族全員
    user_id = request.args.get("user", type=int)
    selected = User.get_or_none(User.id == user_id) if user_id else None

    # ユーザと内訳を1回のクエリでまとめて取得（新しい日付順）
    orders = (
        Order.select(Order, User, Product)
        .join(User)
        .switch(Order)
        .join(Product)
        .order_by(Order.order_date.desc(), Order.id.desc())
    )
    if selected:
        orders = orders.where(Order.user == selected)

    total = sum(order.product.price for order in orders)
    title = f"{selected.name} の履歴" if selected else "家族全員の履歴"
    return render_template(
        "order_list.html",
        title=title,
        items=orders,
        users=users,
        selected=selected,
        total=total,
    )


@order_bp.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        user_id = request.form["user_id"]
        product_id = request.form["product_id"]
        order_date = parse_date(request.form.get("order_date"))
        Order.create(user=user_id, product=product_id, order_date=order_date)
        return redirect(url_for("order.list"))

    users = User.select()
    products = Product.select()
    return render_template(
        "order_add.html",
        users=users,
        products=products,
        today=date.today().isoformat(),
        selected_user=request.args.get("user", type=int),
    )


@order_bp.route("/edit/<int:order_id>", methods=["GET", "POST"])
def edit(order_id):
    order = Order.get_or_none(Order.id == order_id)
    if not order:
        return redirect(url_for("order.list"))

    if request.method == "POST":
        order.user = request.form["user_id"]
        order.product = request.form["product_id"]
        order.order_date = parse_date(request.form.get("order_date"))
        order.save()
        return redirect(url_for("order.list"))

    users = User.select()
    products = Product.select()
    return render_template(
        "order_edit.html", order=order, users=users, products=products
    )
