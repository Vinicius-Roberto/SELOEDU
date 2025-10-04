from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from extensions import login_manager
from models.user import db, User
from routes.user import user_bp
from routes.auth import auth_bp

app = Flask(__name__)
app.secret_key = '123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///seloedu.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.register_blueprint(user_bp, url_prefix='/user')
app.register_blueprint(auth_bp, url_prefix='/auth')

@app.route('/')
def index():
    return render_template('home.html')

with app.app_context():
    db.create_all()
    if not User.query.filter_by(email="admin@seloedu.com").first():
        master = User(nome="Admin Master", email="admin@seloedu.com", role="master")
        master.set_password("123456")
        db.session.add(master)
        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)
