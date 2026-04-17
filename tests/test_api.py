import pytest
import json
from app.models import Provider, Model, LeaderboardEntry


class TestPublicAPI:
    def test_get_providers(self, client, db, sample_provider):
        response = client.get('/api/providers')
        
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 1
        assert data[0]['name'] == 'google'
    
    def test_get_provider_by_id(self, client, db, sample_provider):
        response = client.get(f'/api/providers/{sample_provider.id}')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['id'] == sample_provider.id
        assert data['name'] == 'google'
    
    def test_get_provider_not_found(self, client):
        response = client.get('/api/providers/9999')
        
        assert response.status_code == 404
    
    def test_get_models(self, client, db, sample_model):
        response = client.get('/api/models')
        
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 1
        assert data[0]['name'] == 'veo_2'
    
    def test_get_models_with_filters(self, client, db, sample_model):
        response = client.get('/api/models?model_type=t2v')
        
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 1
        
        response2 = client.get('/api/models?is_open_weight=true')
        data2 = response2.get_json()
        assert len(data2) == 0
    
    def test_get_model_by_id(self, client, db, sample_model):
        response = client.get(f'/api/models/{sample_model.id}')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['id'] == sample_model.id
        assert data['display_name'] == 'Veo 2'
    
    def test_get_leaderboard(self, client, db, sample_leaderboard_entry):
        response = client.get('/api/leaderboard')
        
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) >= 1
    
    def test_get_leaderboard_by_category(self, client, db, sample_leaderboard_entry):
        response = client.get('/api/leaderboard/t2v')
        
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 1
        assert data[0]['category'] == 't2v'
    
    def test_get_leaderboard_with_audio_filter(self, client, db, sample_leaderboard_entry):
        response = client.get('/api/leaderboard/t2v?with_audio=false')
        
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 1
        
        response2 = client.get('/api/leaderboard/t2v?with_audio=true')
        data2 = response2.get_json()
        assert len(data2) == 0
    
    def test_get_stats(self, client, db, sample_provider, sample_model):
        response = client.get('/api/stats')
        
        assert response.status_code == 200
        data = response.get_json()
        
        assert 'total_providers' in data
        assert 'total_models' in data
        assert 't2v_models' in data
        assert 'open_weight_models' in data
        assert data['total_providers'] == 1
        assert data['total_models'] == 1


class TestAdminAPI:
    def test_create_provider(self, client, db):
        data = {
            'name': 'new_provider',
            'display_name': 'New Provider',
            'website': 'https://example.com'
        }
        
        response = client.post(
            '/admin/providers',
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        result = response.get_json()
        assert result['name'] == 'new_provider'
        assert result['display_name'] == 'New Provider'
    
    def test_create_provider_missing_name(self, client):
        data = {
            'display_name': 'Test'
        }
        
        response = client.post(
            '/admin/providers',
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_create_provider_duplicate(self, client, db, sample_provider):
        data = {
            'name': 'google',
            'display_name': 'Duplicate'
        }
        
        response = client.post(
            '/admin/providers',
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_update_provider(self, client, db, sample_provider):
        data = {
            'display_name': 'Updated Google',
            'website': 'https://new.google.com'
        }
        
        response = client.put(
            f'/admin/providers/{sample_provider.id}',
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        result = response.get_json()
        assert result['display_name'] == 'Updated Google'
        assert result['website'] == 'https://new.google.com'
    
    def test_delete_provider(self, client, db, sample_provider):
        response = client.delete(f'/admin/providers/{sample_provider.id}')
        
        assert response.status_code == 200
        
        response2 = client.get(f'/api/providers/{sample_provider.id}')
        assert response2.status_code == 404
    
    def test_delete_provider_with_models(self, client, db, sample_model):
        response = client.delete(f'/admin/providers/{sample_model.provider_id}')
        
        assert response.status_code == 400
    
    def test_create_model(self, client, db, sample_provider):
        data = {
            'provider_id': sample_provider.id,
            'name': 'new_model',
            'display_name': 'New Model',
            'model_type': 't2v',
            'is_open_weight': True,
            'supports_audio': False
        }
        
        response = client.post(
            '/admin/models',
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        result = response.get_json()
        assert result['name'] == 'new_model'
        assert result['is_open_weight'] is True
    
    def test_create_model_missing_provider(self, client):
        data = {
            'name': 'test_model',
            'display_name': 'Test Model'
        }
        
        response = client.post(
            '/admin/models',
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_update_model(self, client, db, sample_model):
        data = {
            'display_name': 'Updated Model',
            'is_open_weight': True
        }
        
        response = client.put(
            f'/admin/models/{sample_model.id}',
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        result = response.get_json()
        assert result['display_name'] == 'Updated Model'
        assert result['is_open_weight'] is True
    
    def test_delete_model(self, client, db, sample_model):
        model_id = sample_model.id
        response = client.delete(f'/admin/models/{model_id}')
        
        assert response.status_code == 200
        
        response2 = client.get(f'/api/models/{model_id}')
        assert response2.status_code == 404
    
    def test_create_leaderboard_entry(self, client, db, sample_model):
        data = {
            'model_id': sample_model.id,
            'category': 't2v',
            'with_audio': False,
            'elo_score': 1350,
            'elo_rank': 2,
            'price_per_minute': 0.75,
            'generation_time': 28.5
        }
        
        response = client.post(
            '/admin/leaderboard',
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        result = response.get_json()
        assert result['elo_score'] == 1350
        assert result['category'] == 't2v'
    
    def test_update_leaderboard_entry(self, client, db, sample_leaderboard_entry):
        data = {
            'elo_score': 1500,
            'elo_rank': 1,
            'price_per_minute': 0.99
        }
        
        response = client.put(
            f'/admin/leaderboard/{sample_leaderboard_entry.id}',
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        result = response.get_json()
        assert result['elo_score'] == 1500
        assert result['elo_rank'] == 1
        assert result['price_per_minute'] == 0.99
    
    def test_delete_leaderboard_entry(self, client, db, sample_leaderboard_entry):
        entry_id = sample_leaderboard_entry.id
        response = client.delete(f'/admin/leaderboard/{entry_id}')
        
        assert response.status_code == 200
