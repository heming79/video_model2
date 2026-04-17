from flask import jsonify, request, render_template
from app.admin import admin_bp
from app import db
from app.models import Provider, Model, LeaderboardEntry, CompareData

@admin_bp.route('/')
def index():
    return render_template('admin/index.html')

@admin_bp.route('/providers', methods=['GET'])
def get_providers():
    providers = Provider.query.order_by(Provider.name).all()
    return jsonify([p.to_dict() for p in providers])

@admin_bp.route('/providers', methods=['POST'])
def create_provider():
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({'error': 'Name is required'}), 400
    
    existing = Provider.query.filter_by(name=data['name']).first()
    if existing:
        return jsonify({'error': 'Provider already exists'}), 400
    
    provider = Provider(
        name=data['name'],
        display_name=data.get('display_name', data['name']),
        logo_url=data.get('logo_url'),
        website=data.get('website'),
        description=data.get('description')
    )
    db.session.add(provider)
    db.session.commit()
    return jsonify(provider.to_dict()), 201

@admin_bp.route('/providers/<int:provider_id>', methods=['PUT'])
def update_provider(provider_id):
    provider = Provider.query.get_or_404(provider_id)
    data = request.get_json()
    
    if 'name' in data:
        provider.name = data['name']
    if 'display_name' in data:
        provider.display_name = data['display_name']
    if 'logo_url' in data:
        provider.logo_url = data['logo_url']
    if 'website' in data:
        provider.website = data['website']
    if 'description' in data:
        provider.description = data['description']
    
    db.session.commit()
    return jsonify(provider.to_dict())

@admin_bp.route('/providers/<int:provider_id>', methods=['DELETE'])
def delete_provider(provider_id):
    provider = Provider.query.get_or_404(provider_id)
    
    if provider.models.count() > 0:
        return jsonify({'error': 'Cannot delete provider with existing models'}), 400
    
    db.session.delete(provider)
    db.session.commit()
    return jsonify({'message': 'Provider deleted'})

@admin_bp.route('/models', methods=['GET'])
def get_models():
    models = Model.query.order_by(Model.id).all()
    return jsonify([m.to_dict() for m in models])

@admin_bp.route('/models', methods=['POST'])
def create_model():
    data = request.get_json()
    if not data or 'name' not in data or 'provider_id' not in data:
        return jsonify({'error': 'Name and provider_id are required'}), 400
    
    provider = Provider.query.get(data['provider_id'])
    if not provider:
        return jsonify({'error': 'Provider not found'}), 404
    
    model = Model(
        provider_id=data['provider_id'],
        name=data['name'],
        display_name=data.get('display_name', data['name']),
        version=data.get('version'),
        model_type=data.get('model_type'),
        is_open_weight=data.get('is_open_weight', False),
        supports_audio=data.get('supports_audio', False),
        thumbnail_url=data.get('thumbnail_url'),
        description=data.get('description')
    )
    db.session.add(model)
    db.session.commit()
    return jsonify(model.to_dict()), 201

@admin_bp.route('/models/<int:model_id>', methods=['PUT'])
def update_model(model_id):
    model = Model.query.get_or_404(model_id)
    data = request.get_json()
    
    if 'name' in data:
        model.name = data['name']
    if 'display_name' in data:
        model.display_name = data['display_name']
    if 'version' in data:
        model.version = data['version']
    if 'model_type' in data:
        model.model_type = data['model_type']
    if 'is_open_weight' in data:
        model.is_open_weight = data['is_open_weight']
    if 'supports_audio' in data:
        model.supports_audio = data['supports_audio']
    if 'thumbnail_url' in data:
        model.thumbnail_url = data['thumbnail_url']
    if 'description' in data:
        model.description = data['description']
    
    db.session.commit()
    return jsonify(model.to_dict())

@admin_bp.route('/models/<int:model_id>', methods=['DELETE'])
def delete_model(model_id):
    model = Model.query.get_or_404(model_id)
    
    LeaderboardEntry.query.filter_by(model_id=model_id).delete()
    CompareData.query.filter_by(model_id=model_id).delete()
    
    db.session.delete(model)
    db.session.commit()
    return jsonify({'message': 'Model deleted'})

@admin_bp.route('/leaderboard', methods=['GET'])
def get_leaderboard():
    entries = LeaderboardEntry.query.order_by(
        LeaderboardEntry.category,
        LeaderboardEntry.with_audio,
        LeaderboardEntry.elo_rank.asc().nulls_last()
    ).all()
    return jsonify([e.to_dict() for e in entries])

@admin_bp.route('/leaderboard', methods=['POST'])
def create_leaderboard_entry():
    data = request.get_json()
    if not data or 'model_id' not in data or 'category' not in data:
        return jsonify({'error': 'model_id and category are required'}), 400
    
    model = Model.query.get(data['model_id'])
    if not model:
        return jsonify({'error': 'Model not found'}), 404
    
    existing = LeaderboardEntry.query.filter_by(
        model_id=data['model_id'],
        category=data['category'],
        with_audio=data.get('with_audio', False)
    ).first()
    
    if existing:
        return jsonify({'error': 'Leaderboard entry already exists for this model, category, and audio setting'}), 400
    
    entry = LeaderboardEntry(
        model_id=data['model_id'],
        category=data['category'],
        with_audio=data.get('with_audio', False),
        elo_score=data.get('elo_score'),
        elo_rank=data.get('elo_rank'),
        generation_time=data.get('generation_time'),
        price_per_minute=data.get('price_per_minute'),
        sample_config=data.get('sample_config')
    )
    db.session.add(entry)
    db.session.commit()
    return jsonify(entry.to_dict()), 201

@admin_bp.route('/leaderboard/<int:entry_id>', methods=['PUT'])
def update_leaderboard_entry(entry_id):
    entry = LeaderboardEntry.query.get_or_404(entry_id)
    data = request.get_json()
    
    if 'elo_score' in data:
        entry.elo_score = data['elo_score']
    if 'elo_rank' in data:
        entry.elo_rank = data['elo_rank']
    if 'generation_time' in data:
        entry.generation_time = data['generation_time']
    if 'price_per_minute' in data:
        entry.price_per_minute = data['price_per_minute']
    if 'sample_config' in data:
        entry.sample_config = data['sample_config']
    
    db.session.commit()
    return jsonify(entry.to_dict())

@admin_bp.route('/leaderboard/<int:entry_id>', methods=['DELETE'])
def delete_leaderboard_entry(entry_id):
    entry = LeaderboardEntry.query.get_or_404(entry_id)
    db.session.delete(entry)
    db.session.commit()
    return jsonify({'message': 'Leaderboard entry deleted'})
