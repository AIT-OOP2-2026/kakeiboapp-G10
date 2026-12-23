from flask import Flask, render_template
from models import initialize_database
from routes import blueprints
from aggregations.category import category_totals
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
    category = category_totals()
    return render_template(
        'index.html',
        monthly=monthly_totals(),
        category_labels=category["labels"],
        category_values=category["values"]
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)