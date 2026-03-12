from flask import Blueprint, render_template

main = Blueprint('main', __name__)

@main.route('/')
@main.route('/index')
def index():
    if current_user.is_authenticated:
        # 查询当前用户的所有任务，按创建时间倒序排列
        tasks = Task.query.filter_by(user_id=current_user.id).order_by(Task.created_at.desc()).all()
        print(f"首页查询到 {len(tasks)} 个任务")  # 调试输出，可在 PyCharm 运行窗口查看
    else:
        tasks = []
    return render_template('index.html', tasks=tasks)

from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from . import db
from .models import Task
from .forms import TaskForm
from datetime import datetime

@main.route('/task/new', methods=['GET', 'POST'])
@login_required
def new_task():
    form = TaskForm()
    if form.validate_on_submit():
        task = Task(
            title=form.title.data,
            description=form.description.data,
            due_date=form.due_date.data,
            priority=form.priority.data,
            completed=form.completed.data,
            user_id=current_user.id
        )
        db.session.add(task)
        db.session.commit()
        flash('任务创建成功！', 'success')
        return redirect(url_for('main.index'))
    return render_template('new_task.html', form=form)


@main.route('/task/<int:task_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_task(task_id):
    # 获取当前用户的任务，确保只能编辑自己的任务
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    form = TaskForm(obj=task)  # 用任务对象预填表单

    if form.validate_on_submit():
        # 更新任务字段
        task.title = form.title.data
        task.description = form.description.data
        task.due_date = form.due_date.data
        task.priority = form.priority.data
        task.completed = form.completed.data
        db.session.commit()
        flash('任务更新成功！', 'success')
        return redirect(url_for('main.index'))

    return render_template('new_task.html', form=form, task=task)

@main.route('/task/<int:task_id>/delete', methods=['POST'])
@login_required
def delete_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    db.session.delete(task)
    db.session.commit()
    flash('任务已删除', 'success')
    return redirect(url_for('main.index'))

@main.route('/task/<int:task_id>/toggle', methods=['POST'])
@login_required
def toggle_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    task.completed = not task.completed
    db.session.commit()
    flash('任务状态已更新', 'success')
    return redirect(url_for('main.index'))



"""
task_id 从 URL 中获取，比如 /task/3/edit。

first_or_404() 在任务不存在或不属于当前用户时返回 404 错误。

TaskForm(obj=task) 用现有任务数据填充表单。

提交验证后更新任务并保存，然后跳转回首页"""