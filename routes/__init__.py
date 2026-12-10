from .user import user_bp
from .usage import usage_bp
from .history import order_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  usage_bp,
  order_bp
]
