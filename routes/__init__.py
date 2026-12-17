from .user import user_bp
from .usage import usage_bp
from .history import order_bp
from .family import family_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  usage_bp,
  order_bp,
  family_bp
]
