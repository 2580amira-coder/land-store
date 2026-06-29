from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash
)

from app.forms.auth import RegisterForm


auth = Blueprint("auth", __name__)


@auth.route("/register", methods=["GET", "POST"])
def register():

    form = RegisterForm()

    if form.validate_on_submit():

        flash(
            "ثبت‌نام با موفقیت انجام شد.",
            "success"
        )

        return redirect(
            url_for("home.index")
        )

    return render_template(
        "auth/register.html",
        form=form
    )