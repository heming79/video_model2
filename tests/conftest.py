import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app, db as _db
from app.models import Provider, Model, LeaderboardEntry


@pytest.fixture(scope='module')
def app():
    app = create_app('testing')
    
    with app.app_context():
        _db.create_all()
        yield app
        _db.drop_all()


@pytest.fixture(scope='module')
def client(app):
    return app.test_client()


@pytest.fixture(scope='function')
def db(app):
    with app.app_context():
        _db.create_all()
        yield _db
        _db.session.rollback()
        for table in reversed(_db.metadata.sorted_tables):
            _db.session.execute(table.delete())
        _db.session.commit()


@pytest.fixture
def sample_provider(db):
    provider = Provider(
        name='google',
        display_name='Google',
        website='https://google.com'
    )
    db.session.add(provider)
    db.session.commit()
    return provider


@pytest.fixture
def sample_model(db, sample_provider):
    model = Model(
        provider_id=sample_provider.id,
        name='veo_2',
        display_name='Veo 2',
        model_type='t2v',
        is_open_weight=False,
        supports_audio=False
    )
    db.session.add(model)
    db.session.commit()
    return model


@pytest.fixture
def sample_leaderboard_entry(db, sample_model):
    entry = LeaderboardEntry(
        model_id=sample_model.id,
        category='t2v',
        with_audio=False,
        elo_score=1200,
        elo_rank=1,
        price_per_minute=0.50,
        generation_time=30.5
    )
    db.session.add(entry)
    db.session.commit()
    return entry
