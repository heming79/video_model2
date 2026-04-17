from datetime import datetime
from app import db

class Provider(db.Model):
    __tablename__ = 'providers'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    display_name = db.Column(db.String(100), nullable=False)
    logo_url = db.Column(db.String(500))
    website = db.Column(db.String(500))
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    models = db.relationship('Model', backref='provider', lazy='dynamic')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'display_name': self.display_name,
            'logo_url': self.logo_url,
            'website': self.website,
            'description': self.description,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class Model(db.Model):
    __tablename__ = 'models'
    
    id = db.Column(db.Integer, primary_key=True)
    provider_id = db.Column(db.Integer, db.ForeignKey('providers.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    display_name = db.Column(db.String(200), nullable=False)
    version = db.Column(db.String(50))
    model_type = db.Column(db.String(50))
    is_open_weight = db.Column(db.Boolean, default=False)
    supports_audio = db.Column(db.Boolean, default=False)
    thumbnail_url = db.Column(db.String(500))
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    leaderboard_entries = db.relationship('LeaderboardEntry', backref='model', lazy='dynamic')
    
    def to_dict(self):
        return {
            'id': self.id,
            'provider_id': self.provider_id,
            'provider_name': self.provider.display_name if self.provider else None,
            'provider_logo_url': self.provider.logo_url if self.provider else None,
            'name': self.name,
            'display_name': self.display_name,
            'version': self.version,
            'model_type': self.model_type,
            'is_open_weight': self.is_open_weight,
            'supports_audio': self.supports_audio,
            'thumbnail_url': self.thumbnail_url,
            'description': self.description,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class LeaderboardEntry(db.Model):
    __tablename__ = 'leaderboard_entries'
    
    id = db.Column(db.Integer, primary_key=True)
    model_id = db.Column(db.Integer, db.ForeignKey('models.id'), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    with_audio = db.Column(db.Boolean, default=False)
    elo_score = db.Column(db.Integer)
    elo_rank = db.Column(db.Integer)
    generation_time = db.Column(db.Float)
    price_per_minute = db.Column(db.Float)
    sample_config = db.Column(db.JSON)
    scraped_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (
        db.UniqueConstraint('model_id', 'category', 'with_audio', name='uq_leaderboard_model_category_audio'),
    )
    
    def to_dict(self):
        model_data = self.model.to_dict() if self.model else {}
        return {
            'id': self.id,
            'model_id': self.model_id,
            'category': self.category,
            'with_audio': self.with_audio,
            'elo_score': self.elo_score,
            'elo_rank': self.elo_rank,
            'generation_time': self.generation_time,
            'price_per_minute': self.price_per_minute,
            'sample_config': self.sample_config,
            'scraped_at': self.scraped_at.isoformat() if self.scraped_at else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            **model_data
        }

class CompareData(db.Model):
    __tablename__ = 'compare_data'
    
    id = db.Column(db.Integer, primary_key=True)
    model_id = db.Column(db.Integer, db.ForeignKey('models.id'), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    with_audio = db.Column(db.Boolean, default=False)
    data_type = db.Column(db.String(50), nullable=False)
    value = db.Column(db.Float)
    data_metadata = db.Column('metadata', db.JSON)
    scraped_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'model_id': self.model_id,
            'category': self.category,
            'with_audio': self.with_audio,
            'data_type': self.data_type,
            'value': self.value,
            'metadata': self.data_metadata,
            'scraped_at': self.scraped_at.isoformat() if self.scraped_at else None,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
