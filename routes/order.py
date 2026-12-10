from flask import Blueprint, render_template, request, redirect, url_for
from models import Order, User, Usage
from datetime import datetime

# Blueprintの作成
order_bp = Blueprint('order', __name__, url_prefix='/orders')


@order_bp.route('/')
def list():
    orders = Order.select()
    return render_template('order_list.html', title='注文一覧', items=orders)


@order_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        user_id = request.form['user_id']
        usage_id = request.form['usage_id']
        order_date = datetime.now()
        Order.create(user=user_id, usage=usage_id, order_date=order_date)
        return redirect(url_for('order.list'))
    
    users = User.select()
    usages = Usage.select()
    return render_template('order_add.html', users=users, usages=usages)


@order_bp.route('/edit/<int:order_id>', methods=['GET', 'POST'])
def edit(order_id):
    order = Order.get_or_none(Order.id == order_id)
    if not order:
        return redirect(url_for('order.list'))

    if request.method == 'POST':
        order.user = request.form['user_id']
        order.usage = request.form['usage_id']
        order.save()
        return redirect(url_for('order.list'))

    users = User.select()
    usages = Usage.select()
    return render_template('order_edit.html', order=order, users=users, usages=usages)