from flask import Flask, request, session
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_login import LoginManager
from flask_babel import Babel
from config import config

db = SQLAlchemy()
login_manager = LoginManager()
babel = Babel()

def get_locale():
    if 'language' in session:
        return session['language']
    return request.accept_languages.best_match(['en', 'zh']) or 'en'

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    CORS(app)
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'admin_bp.login'
    login_manager.login_message = '请先登录以访问此页面。'
    
    babel.init_app(app, locale_selector=get_locale)
    
    @app.context_processor
    def inject_language():
        return dict(current_language=session.get('language', 'en'))
    
    from app.models import User
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    from app.api import api_bp
    from app.admin import admin_bp
    from app.main import main_bp
    
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(main_bp)
    
    with app.app_context():
        db.create_all()
        create_default_admin()
    
    return app

def create_default_admin():
    from app.models import User
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(
            username='admin',
            email='admin@example.com',
            is_admin=True,
            is_active=True
        )
        admin.set_password('Ad20mi@26n')
        db.session.add(admin)
        db.session.commit()
        print('默认管理员用户已创建: admin / Ad20mi@26n')
