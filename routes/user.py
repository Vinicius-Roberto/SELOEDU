from flask import Blueprint, render_template
from flask_login import login_required, current_user

user_bp = Blueprint('user', __name__, template_folder='templates')

@user_bp.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', name=current_user.nome)

@user_bp.route('/settings')
@login_required
def settings():
    return render_template('users.html')
