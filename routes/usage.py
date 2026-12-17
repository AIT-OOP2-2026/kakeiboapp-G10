from flask import Blueprint, render_template, request, redirect, url_for
from models import Usage

# Blueprintの作成
usage_bp = Blueprint('usage', __name__, url_prefix='/usages')


@usage_bp.route('/')
def list():
    usages = Usage.select()
    return render_template('usage_list.html', title='製品一覧', items=usages)


@usage_bp.route('/add', methods=['GET', 'POST'])
def add():
    
    # POSTで送られてきたデータは登録
    if request.method == 'POST':
        category = request.form['category']
        name = request.form['name']
        payment = request.form['payment']
        price = request.form['price']
        Usage.create(category=category, name=name, payment=payment, price=price)
        return redirect(url_for('usage.list'))
    
    return render_template('usage_add.html')


@usage_bp.route('/edit/<int:usage_id>', methods=['GET', 'POST'])
def edit(usage_id):
    usage = Usage.get_or_none(Usage.id == usage_id)
    if not usage:
        return redirect(url_for('usage.list'))

    if request.method == 'POST':
        usage.category = request.form['category']
        usage.name = request.form['name']
        usage.payment = request.form['payment']
        usage.price = request.form['price']
        usage.save()
        return redirect(url_for('usage.list'))

    return render_template('usage_edit.html', usage=usage)