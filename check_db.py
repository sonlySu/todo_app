# check_db.py
from app import create_app, db
from app.models import User, Task

app = create_app()
with app.app_context():
    user = User.query.filter_by(username='八百').first()
    if user:
        tasks = Task.query.filter_by(user_id=user.id).all()
        print(f"用户 {user.username} 有 {len(tasks)} 个任务")
        for task in tasks:
            print(f"ID: {task.id}, 标题: {task.title}")
    else:
        print("用户不存在")