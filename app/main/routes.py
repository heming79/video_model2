from flask import render_template, request, jsonify, session, redirect, url_for
from flask_babel import _
from app.main import main_bp
from app import db
from app.models import Model, Provider, LeaderboardEntry
from sqlalchemy import func

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/models')
def models():
    return render_template('models.html')

@main_bp.route('/leaderboard/<category>')
def leaderboard(category):
    with_audio = request.args.get('with_audio', 'false').lower() == 'true'
    return render_template('leaderboard.html', category=category, with_audio=with_audio)

@main_bp.route('/compare')
def compare():
    return render_template('compare.html')

@main_bp.route('/language/<lang>')
def set_language(lang):
    if lang in ['en', 'zh']:
        session['language'] = lang
    referrer = request.referrer or url_for('main.index')
    return redirect(referrer)
