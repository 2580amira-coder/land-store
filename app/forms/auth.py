from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField
)
from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    EqualTo
)


class RegisterForm(FlaskForm):

    username = StringField(
        "نام کاربری",
        validators=[
            DataRequired(),
            Length(min=3, max=50)
        ]
    )

    email = StringField(
        "ایمیل",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "رمز عبور",
        validators=[
            DataRequired(),
            Length(min=8)
        ]
    )

    confirm_password = PasswordField(
        "تکرار رمز عبور",
        validators=[
            DataRequired(),
            EqualTo(
                "password",
                message="رمزهای عبور یکسان نیستند."
            )
        ]
    )

    submit = SubmitField("ثبت نام")