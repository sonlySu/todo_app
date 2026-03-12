from app import create_app, db
from app.models import User, Task

app = create_app()
with app.app_context():
    db.create_all()
    print("数据库表创建成功！")