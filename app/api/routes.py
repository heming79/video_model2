from flask import jsonify, request
from app.api import api_bp
from app import db
from app.models import Provider, Model, LeaderboardEntry, CompareData
from sqlalchemy import and_, or_

def str_to_bool(value):
    if value is None:
        return None
    return value.lower() in ('true', '1', 'yes', 't')

@api_bp.route('/providers', methods=['GET'])
def get_providers():
    providers = Provider.query.order_by(Provider.name).all()
    return jsonify([p.to_dict() for p in providers])

@api_bp.route('/providers/<int:provider_id>', methods=['GET'])
def get_provider(provider_id):
    provider = Provider.query.get_or_404(provider_id)
    return jsonify(provider.to_dict())

@api_bp.route('/models', methods=['GET'])
def get_models():
    query = Model.query
    
    provider_id = request.args.get('provider_id', type=int)
    model_type = request.args.get('model_type')
    is_open_weight = str_to_bool(request.args.get('is_open_weight'))
    supports_audio = str_to_bool(request.args.get('supports_audio'))
    
    if provider_id:
        query = query.filter(Model.provider_id == provider_id)
    if model_type:
        query = query.filter(Model.model_type == model_type)
    if is_open_weight is not None:
        query = query.filter(Model.is_open_weight == is_open_weight)
    if supports_audio is not None:
        query = query.filter(Model.supports_audio == supports_audio)
    
    models = query.order_by(Model.id).all()
    return jsonify([m.to_dict() for m in models])

@api_bp.route('/models/<int:model_id>', methods=['GET'])
def get_model(model_id):
    model = Model.query.get_or_404(model_id)
    return jsonify(model.to_dict())

@api_bp.route('/leaderboard', methods=['GET'])
def get_leaderboard():
    query = LeaderboardEntry.query
    
    category = request.args.get('category')
    with_audio = str_to_bool(request.args.get('with_audio'))
    model_id = request.args.get('model_id', type=int)
    
    if category:
        query = query.filter(LeaderboardEntry.category == category)
    if with_audio is not None:
        query = query.filter(LeaderboardEntry.with_audio == with_audio)
    if model_id:
        query = query.filter(LeaderboardEntry.model_id == model_id)
    
    entries = query.order_by(LeaderboardEntry.elo_rank.asc()).all()
    return jsonify([e.to_dict() for e in entries])

@api_bp.route('/leaderboard/<string:category>', methods=['GET'])
def get_leaderboard_by_category(category):
    with_audio = str_to_bool(request.args.get('with_audio'))
    
    query = LeaderboardEntry.query.filter(LeaderboardEntry.category == category)
    if with_audio is not None:
        query = query.filter(LeaderboardEntry.with_audio == with_audio)
    
    entries = query.order_by(LeaderboardEntry.elo_rank.asc()).all()
    return jsonify([e.to_dict() for e in entries])

@api_bp.route('/compare', methods=['GET'])
def get_compare_data():
    query = CompareData.query
    
    category = request.args.get('category')
    with_audio = str_to_bool(request.args.get('with_audio'))
    data_type = request.args.get('data_type')
    
    if category:
        query = query.filter(CompareData.category == category)
    if with_audio is not None:
        query = query.filter(CompareData.with_audio == with_audio)
    if data_type:
        query = query.filter(CompareData.data_type == data_type)
    
    entries = query.all()
    return jsonify([e.to_dict() for e in entries])

@api_bp.route('/stats', methods=['GET'])
def get_stats():
    stats = {
        'total_providers': Provider.query.count(),
        'total_models': Model.query.count(),
        't2v_models': Model.query.filter(Model.model_type == 't2v').count(),
        'i2v_models': Model.query.filter(Model.model_type == 'i2v').count(),
        'open_weight_models': Model.query.filter(Model.is_open_weight == True).count(),
        'audio_supported_models': Model.query.filter(Model.supports_audio == True).count(),
    }
    
    highest_elo = db.session.query(db.func.max(LeaderboardEntry.elo_score)).scalar()
    if highest_elo:
        stats['highest_elo'] = highest_elo
        best_model = LeaderboardEntry.query.filter(LeaderboardEntry.elo_score == highest_elo).first()
        if best_model and best_model.model:
            stats['best_model_name'] = best_model.model.display_name
    
    return jsonify(stats)
