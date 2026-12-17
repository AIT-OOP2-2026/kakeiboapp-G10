from flask import Flask, render_template
from models import initialize_database, Order, Usage
from routes import blueprints
from aggregations.monthly import monthly_totals

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

# ホームページのルート
@app.route('/')
def index():
    # 内訳（Usage）からカテゴリーごとの合計金額を集計
    category_totals = {}
    for order in Order.select(Order, Usage).join(Usage):
        cat = order.usage.category
        price = int(order.usage.price)
        category_totals[cat] = category_totals.get(cat, 0) + price

    return render_template(
        'index.html',
        monthly=monthly_totals(),
        category_labels=list(category_totals.keys()),
        category_values=list(category_totals.values())
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)