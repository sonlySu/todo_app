from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, TextAreaField, SelectField, DateTimeField
from wtforms.validators import DataRequired, Length, EqualTo, ValidationError
from .models import User


class LoginForm(FlaskForm):
    username = StringField('用户名', validators=[DataRequired(), Length(1, 64)])
    password = PasswordField('密码', validators=[DataRequired()])
    remember = BooleanField('记住我')
    submit = SubmitField('登录')


class RegistrationForm(FlaskForm):
    username = StringField('用户名', validators=[DataRequired(), Length(1, 64)])
    password = PasswordField('密码', validators=[DataRequired(), Length(6, 20)])
    password2 = PasswordField('确认密码', validators=[DataRequired(), EqualTo('password', message='两次密码不一致')])
    submit = SubmitField('注册')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('用户名已存在，请换一个')

from wtforms import StringField, TextAreaField, SelectField, DateTimeField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Optional

class TaskForm(FlaskForm):
    title = StringField('任务标题', validators=[DataRequired()])
    description = TextAreaField('任务描述', validators=[Optional()])
    due_date = DateTimeField('截止日期', format='%Y-%m-%d %H:%M', validators=[Optional()])
    priority = SelectField('优先级', choices=[('high', '高'), ('mid', '中'), ('low', '低')], default='mid')
    completed = BooleanField('是否完成', default=False)
    submit = SubmitField('保存任务')