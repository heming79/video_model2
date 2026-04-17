import pytest
from app.models import Provider, Model, LeaderboardEntry, CompareData
from datetime import datetime


class TestProvider:
    def test_provider_creation(self, db):
        provider = Provider(
            name='test_provider',
            display_name='Test Provider',
            logo_url='https://example.com/logo.png',
            website='https://example.com'
        )
        db.session.add(provider)
        db.session.commit()
        
        assert provider.id is not None
        assert provider.name == 'test_provider'
        assert provider.display_name == 'Test Provider'
        assert provider.created_at is not None
    
    def test_provider_to_dict(self, sample_provider):
        data = sample_provider.to_dict()
        
        assert 'id' in data
        assert data['name'] == 'google'
        assert data['display_name'] == 'Google'
        assert 'created_at' in data
    
    def test_provider_unique_name(self, db):
        provider1 = Provider(name='unique_test', display_name='Test 1')
        db.session.add(provider1)
        db.session.commit()
        
        provider2 = Provider(name='unique_test', display_name='Test 2')
        db.session.add(provider2)
        
        with pytest.raises(Exception):
            db.session.commit()
        
        db.session.rollback()


class TestModel:
    def test_model_creation(self, db, sample_provider):
        model = Model(
            provider_id=sample_provider.id,
            name='test_model',
            display_name='Test Model',
            version='1.0',
            model_type='t2v',
            is_open_weight=True,
            supports_audio=True
        )
        db.session.add(model)
        db.session.commit()
        
        assert model.id is not None
        assert model.name == 'test_model'
        assert model.display_name == 'Test Model'
        assert model.is_open_weight is True
        assert model.supports_audio is True
        assert model.provider == sample_provider
    
    def test_model_to_dict(self, sample_model):
        data = sample_model.to_dict()
        
        assert 'id' in data
        assert data['name'] == 'veo_2'
        assert data['display_name'] == 'Veo 2'
        assert data['model_type'] == 't2v'
        assert 'provider_name' in data
    
    def test_model_relationship(self, db, sample_provider, sample_model):
        assert sample_provider in sample_model.provider
        
        models_count = sample_provider.models.count()
        assert models_count == 1


class TestLeaderboardEntry:
    def test_leaderboard_entry_creation(self, db, sample_model):
        entry = LeaderboardEntry(
            model_id=sample_model.id,
            category='t2v',
            with_audio=False,
            elo_score=1300,
            elo_rank=1,
            price_per_minute=0.75,
            generation_time=25.5
        )
        db.session.add(entry)
        db.session.commit()
        
        assert entry.id is not None
        assert entry.category == 't2v'
        assert entry.elo_score == 1300
        assert entry.model == sample_model
    
    def test_leaderboard_to_dict(self, sample_leaderboard_entry):
        data = sample_leaderboard_entry.to_dict()
        
        assert 'id' in data
        assert data['category'] == 't2v'
        assert data['elo_score'] == 1200
        assert 'display_name' in data
    
    def test_unique_constraint(self, db, sample_model):
        entry1 = LeaderboardEntry(
            model_id=sample_model.id,
            category='t2v',
            with_audio=False,
            elo_score=1200
        )
        db.session.add(entry1)
        db.session.commit()
        
        entry2 = LeaderboardEntry(
            model_id=sample_model.id,
            category='t2v',
            with_audio=False,
            elo_score=1300
        )
        db.session.add(entry2)
        
        with pytest.raises(Exception):
            db.session.commit()
        
        db.session.rollback()
    
    def test_different_categories_allowed(self, db, sample_model):
        entry1 = LeaderboardEntry(
            model_id=sample_model.id,
            category='t2v',
            with_audio=False,
            elo_score=1200
        )
        db.session.add(entry1)
        
        entry2 = LeaderboardEntry(
            model_id=sample_model.id,
            category='t2v',
            with_audio=True,
            elo_score=1100
        )
        db.session.add(entry2)
        
        entry3 = LeaderboardEntry(
            model_id=sample_model.id,
            category='i2v',
            with_audio=False,
            elo_score=1150
        )
        db.session.add(entry3)
        
        db.session.commit()
        
        assert LeaderboardEntry.query.count() == 3


class TestCompareData:
    def test_compare_data_creation(self, db, sample_model):
        compare = CompareData(
            model_id=sample_model.id,
            category='t2v',
            with_audio=False,
            data_type='elo',
            value=1200.0,
            metadata={'source': 'test'}
        )
        db.session.add(compare)
        db.session.commit()
        
        assert compare.id is not None
        assert compare.data_type == 'elo'
        assert compare.value == 1200.0
    
    def test_compare_data_to_dict(self, db, sample_model):
        compare = CompareData(
            model_id=sample_model.id,
            category='t2v',
            with_audio=False,
            data_type='price',
            value=0.50
        )
        db.session.add(compare)
        db.session.commit()
        
        data = compare.to_dict()
        assert 'id' in data
        assert data['data_type'] == 'price'
        assert data['value'] == 0.50
