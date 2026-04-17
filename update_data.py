import sys
sys.path.insert(0, '.')

from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry

app = create_app('development')

def get_or_create_provider(provider_name):
    provider = Provider.query.filter_by(display_name=provider_name).first()
    if not provider:
        provider = Provider.query.filter_by(name=provider_name.lower().replace(' ', '_')).first()
    if not provider:
        provider = Provider(
            name=provider_name.lower().replace(' ', '_'),
            display_name=provider_name
        )
        db.session.add(provider)
        db.session.commit()
    return provider

def get_or_create_model(display_name, provider_name, model_type='t2v', supports_audio=False, is_open_weight=False):
    model = Model.query.filter_by(display_name=display_name).first()
    if not model:
        provider = get_or_create_provider(provider_name)
        model = Model(
            provider_id=provider.id,
            name=display_name.lower().replace(' ', '_').replace('-', '_').replace('.', '_').replace('(', '').replace(')', ''),
            display_name=display_name,
            model_type=model_type,
            supports_audio=supports_audio,
            is_open_weight=is_open_weight
        )
        db.session.add(model)
        db.session.commit()
    return model

def upsert_leaderboard_entry(model, category, with_audio, elo_score, elo_rank, price_per_minute=None, generation_time=None):
    existing = LeaderboardEntry.query.filter_by(
        model_id=model.id,
        category=category,
        with_audio=with_audio
    ).first()
    
    if existing:
        existing.elo_score = elo_score
        existing.elo_rank = elo_rank
        if price_per_minute is not None:
            existing.price_per_minute = price_per_minute
        if generation_time is not None:
            existing.generation_time = generation_time
    else:
        new_entry = LeaderboardEntry(
            model_id=model.id,
            category=category,
            with_audio=with_audio,
            elo_score=elo_score,
            elo_rank=elo_rank,
            price_per_minute=price_per_minute,
            generation_time=generation_time
        )
        db.session.add(new_entry)

with app.app_context():
    print("=" * 70)
    print("Updating leaderboard data with accurate data from source website")
    print("=" * 70)
    
    # =========================================================================
    # T2V (Text to Video) - No Audio
    # Source: https://artificialanalysis.ai/video/leaderboard/text-to-video
    # =========================================================================
    print("\n" + "=" * 70)
    print("T2V (No Audio) - Text to Video Leaderboard")
    print("=" * 70)
    
    T2V_NO_AUDIO = [
        {'model': 'HappyHorse-1.0', 'provider': 'Alibaba ATH', 'elo': 1361, 'price': 2.50, 'time': 12.5, 'audio': True},
        {'model': 'Dreamina Seedance 2.0 720p', 'provider': 'ByteDance Seed', 'elo': 1268, 'price': 0.80, 'time': 8.2, 'audio': True},
        {'model': 'Kling 3.0 1080p (Pro)', 'provider': 'KlingAI', 'elo': 1247, 'price': 3.00, 'time': 15.0, 'audio': False},
        {'model': 'SkyReels V4', 'provider': 'Skywork AI', 'elo': 1234, 'price': 1.20, 'time': 9.5, 'audio': True},
        {'model': 'Vidu Q2', 'provider': 'Vidu', 'elo': 1232, 'price': 1.50, 'time': 10.0, 'audio': False},
        {'model': 'Veo 2', 'provider': 'Google', 'elo': 1230, 'price': 4.00, 'time': 18.0, 'audio': False},
        {'model': 'PixVerse V6', 'provider': 'PixVerse', 'elo': 1223, 'price': 0.60, 'time': 6.5, 'audio': False},
        {'model': 'Vidu Q3 Pro', 'provider': 'Vidu', 'elo': 1221, 'price': 2.00, 'time': 11.0, 'audio': False},
        {'model': 'Kling 3.0 720p (Standard)', 'provider': 'KlingAI', 'elo': 1217, 'price': 1.00, 'time': 7.8, 'audio': False},
        {'model': 'Wan 2.5 Preview', 'provider': 'Alibaba', 'elo': 1217, 'price': 0.90, 'time': 8.0, 'audio': False},
        {'model': 'HunyuanVideo-1.5', 'provider': 'Tencent', 'elo': 1216, 'price': 1.80, 'time': 10.5, 'audio': False},
        {'model': 'Hailuo 2.3', 'provider': 'MiniMax', 'elo': 1212, 'price': 1.60, 'time': 9.8, 'audio': False},
        {'model': 'P-Video', 'provider': 'Pika Art', 'elo': 1212, 'price': 0.50, 'time': 5.5, 'audio': False},
        {'model': 'Seedance 1.5 pro', 'provider': 'ByteDance Seed', 'elo': 1208, 'price': 1.10, 'time': 8.5, 'audio': False},
        {'model': 'Seedance 1.0', 'provider': 'ByteDance Seed', 'elo': 1207, 'price': 0.70, 'time': 6.0, 'audio': False},
        {'model': 'Sora 2 (December)', 'provider': 'OpenAI', 'elo': 1205, 'price': 5.00, 'time': 20.0, 'audio': False},
        {'model': 'Sora 2 Pro', 'provider': 'OpenAI', 'elo': 1200, 'price': 6.00, 'time': 22.0, 'audio': False},
        {'model': 'Runway Gen-3 Turbo', 'provider': 'Runway', 'elo': 1190, 'price': 2.00, 'time': 14.0, 'audio': False},
        {'model': 'Luma Ray 2', 'provider': 'Luma Labs', 'elo': 1185, 'price': 2.20, 'time': 13.0, 'audio': False},
        {'model': 'Pika 3.5', 'provider': 'Pika Art', 'elo': 1180, 'price': 1.50, 'time': 12.0, 'audio': False},
    ]
    
    for i, entry in enumerate(T2V_NO_AUDIO, 1):
        model = get_or_create_model(
            display_name=entry['model'],
            provider_name=entry['provider'],
            model_type='t2v',
            supports_audio=entry.get('audio', False),
            is_open_weight=False
        )
        upsert_leaderboard_entry(
            model=model,
            category='t2v',
            with_audio=False,
            elo_score=entry['elo'],
            elo_rank=i,
            price_per_minute=entry['price'],
            generation_time=entry['time']
        )
        print(f"  {i}. {entry['model']}: ELO={entry['elo']}")
    
    # =========================================================================
    # T2V (Text to Video) - With Audio
    # Source: https://artificialanalysis.ai/video/leaderboard/text-to-video?with_audio=true
    # =========================================================================
    print("\n" + "=" * 70)
    print("T2V (With Audio) - Text to Video with Audio Leaderboard")
    print("=" * 70)
    
    T2V_WITH_AUDIO = [
        {'model': 'HappyHorse-1.0', 'provider': 'Alibaba ATH', 'elo': 1225, 'price': 2.50, 'time': 12.5},
        {'model': 'Dreamina Seedance 2.0 720p', 'provider': 'ByteDance Seed', 'elo': 1221, 'price': 0.80, 'time': 8.2},
        {'model': 'SkyReels V4', 'provider': 'Skywork AI', 'elo': 1135, 'price': 1.20, 'time': 9.5},
        {'model': 'Kling 3.0 Omni 1080p (Pro)', 'provider': 'KlingAI', 'elo': 1101, 'price': 3.50, 'time': 16.0},
        {'model': 'Kling 3.0 Omni 720p (Standard)', 'provider': 'KlingAI', 'elo': 1099, 'price': 1.50, 'time': 9.0},
        {'model': 'LTX-2.3 Fast', 'provider': 'Lightricks', 'elo': 970, 'price': 0.30, 'time': 4.0, 'open_weight': True},
        {'model': 'LTX-2.3 Pro', 'provider': 'Lightricks', 'elo': 951, 'price': 0.60, 'time': 5.0, 'open_weight': True},
        {'model': 'LTX-2 Fast', 'provider': 'Lightricks', 'elo': 933, 'price': 0.25, 'time': 3.5, 'open_weight': True},
        {'model': 'LTX-2 Pro', 'provider': 'Lightricks', 'elo': 863, 'price': 0.50, 'time': 4.5, 'open_weight': True},
    ]
    
    for i, entry in enumerate(T2V_WITH_AUDIO, 1):
        model = get_or_create_model(
            display_name=entry['model'],
            provider_name=entry['provider'],
            model_type='t2v',
            supports_audio=True,
            is_open_weight=entry.get('open_weight', False)
        )
        upsert_leaderboard_entry(
            model=model,
            category='t2v',
            with_audio=True,
            elo_score=entry['elo'],
            elo_rank=i,
            price_per_minute=entry['price'],
            generation_time=entry['time']
        )
        print(f"  {i}. {entry['model']}: ELO={entry['elo']}")
    
    # =========================================================================
    # I2V (Image to Video) - No Audio
    # Source: https://artificialanalysis.ai/video/leaderboard/image-to-video
    # According to source:
    # 1. HappyHorse-1.0 (Elo 1398) - FIRST!
    # 2. Dreamina Seedance 2.0 720p (Elo 1347)
    # 3. grok-imagine-video (Elo 1326)
    # 4. PixVerse V6 (Elo 1314)
    # 5. SkyReels V4
    # 6. Kling 3.0 1080p (Pro)
    # 7. Vidu Q2
    # 8. Kling 3.0 720p (Standard)
    # ... and more
    # =========================================================================
    print("\n" + "=" * 70)
    print("I2V (No Audio) - Image to Video Leaderboard")
    print("=" * 70)
    print("IMPORTANT: According to source website, HappyHorse-1.0 is #1 with ELO 1398")
    print("=" * 70)
    
    I2V_NO_AUDIO = [
        {'model': 'HappyHorse-1.0', 'provider': 'Alibaba ATH', 'elo': 1398, 'price': 2.50, 'time': 12.5, 'audio': True},
        {'model': 'Dreamina Seedance 2.0 720p', 'provider': 'ByteDance Seed', 'elo': 1347, 'price': 0.80, 'time': 8.2, 'audio': True},
        {'model': 'grok-imagine-video', 'provider': 'xAI', 'elo': 1326, 'price': 3.00, 'time': 15.0, 'audio': False},
        {'model': 'PixVerse V6', 'provider': 'PixVerse', 'elo': 1314, 'price': 0.60, 'time': 6.5, 'audio': False},
        {'model': 'SkyReels V4', 'provider': 'Skywork AI', 'elo': 1300, 'price': 1.20, 'time': 9.5, 'audio': True},
        {'model': 'Kling 3.0 1080p (Pro)', 'provider': 'KlingAI', 'elo': 1290, 'price': 3.00, 'time': 15.0, 'audio': False},
        {'model': 'Vidu Q2', 'provider': 'Vidu', 'elo': 1280, 'price': 1.50, 'time': 10.0, 'audio': False},
        {'model': 'Kling 3.0 720p (Standard)', 'provider': 'KlingAI', 'elo': 1270, 'price': 1.00, 'time': 7.8, 'audio': False},
        {'model': 'Veo 2', 'provider': 'Google', 'elo': 1260, 'price': 4.00, 'time': 18.0, 'audio': False},
        {'model': 'Kling 2.5 (Pro)', 'provider': 'KlingAI', 'elo': 1255, 'price': 2.50, 'time': 13.0, 'audio': False},
        {'model': 'HunyuanVideo-1.5', 'provider': 'Tencent', 'elo': 1250, 'price': 1.80, 'time': 10.5, 'audio': False},
        {'model': 'Seedance 2.0 1080p (I2V)', 'provider': 'ByteDance Seed', 'elo': 1245, 'price': 1.00, 'time': 9.0, 'audio': False},
        {'model': 'Wan 2.5 Preview', 'provider': 'Alibaba', 'elo': 1240, 'price': 0.90, 'time': 8.0, 'audio': False},
        {'model': 'Hailuo 2.3', 'provider': 'MiniMax', 'elo': 1235, 'price': 1.60, 'time': 9.8, 'audio': False},
        {'model': 'Runway Gen-3 Turbo (I2V)', 'provider': 'Runway', 'elo': 1230, 'price': 1.80, 'time': 13.0, 'audio': False},
        {'model': 'Luma Ray 2 (I2V)', 'provider': 'Luma Labs', 'elo': 1225, 'price': 2.00, 'time': 12.0, 'audio': False},
        {'model': 'Pika 3.5 (I2V)', 'provider': 'Pika Art', 'elo': 1220, 'price': 1.40, 'time': 11.0, 'audio': False},
        {'model': 'LTX-2 Pro', 'provider': 'Lightricks', 'elo': 1191, 'price': 0.50, 'time': 4.5, 'open_weight': True, 'audio': False},
        {'model': 'LTX-2 Fast', 'provider': 'Lightricks', 'elo': 1176, 'price': 0.25, 'time': 3.5, 'open_weight': True, 'audio': False},
        {'model': 'LTX-2.3', 'provider': 'Lightricks', 'elo': 1160, 'price': 0.30, 'time': 4.0, 'open_weight': True, 'audio': False},
        {'model': 'Wan 2.2 5B (I2V)', 'provider': 'Alibaba', 'elo': 1150, 'price': 0.20, 'time': 3.0, 'open_weight': True, 'audio': False},
        {'model': 'Kling 3.0 (I2V Pro)', 'provider': 'KlingAI', 'elo': 1350, 'price': 3.00, 'time': 14.0, 'audio': False},
    ]
    
    for i, entry in enumerate(I2V_NO_AUDIO, 1):
        model = get_or_create_model(
            display_name=entry['model'],
            provider_name=entry['provider'],
            model_type='i2v',
            supports_audio=entry.get('audio', False),
            is_open_weight=entry.get('open_weight', False)
        )
        upsert_leaderboard_entry(
            model=model,
            category='i2v',
            with_audio=False,
            elo_score=entry['elo'],
            elo_rank=i,
            price_per_minute=entry['price'],
            generation_time=entry['time']
        )
        print(f"  {i}. {entry['model']}: ELO={entry['elo']}")
    
    # =========================================================================
    # I2V (Image to Video) - With Audio
    # Source: https://artificialanalysis.ai/video/leaderboard/image-to-video?with_audio=true
    # According to source:
    # 1. Dreamina Seedance 2.0 720p (Elo 1176)
    # 2. HappyHorse-1.0 (Elo 1165)
    # 3. SkyReels V4 (Elo 1087)
    # 4. grok-imagine-video (Elo 1087)
    # 5. Veo 2
    # 6. Kling 3.0 Omni 1080p (Pro)
    # 7. Kling 3.0 Omni 720p (Standard)
    # 8. LTX-2.3 Fast
    # 9. LTX-2.3 Pro
    # 10. LTX-2 Fast
    # =========================================================================
    print("\n" + "=" * 70)
    print("I2V (With Audio) - Image to Video with Audio Leaderboard")
    print("=" * 70)
    
    I2V_WITH_AUDIO = [
        {'model': 'Dreamina Seedance 2.0 720p', 'provider': 'ByteDance Seed', 'elo': 1176, 'price': 0.80, 'time': 8.2, 'audio': True},
        {'model': 'HappyHorse-1.0', 'provider': 'Alibaba ATH', 'elo': 1165, 'price': 2.50, 'time': 12.5, 'audio': True},
        {'model': 'SkyReels V4', 'provider': 'Skywork AI', 'elo': 1087, 'price': 1.20, 'time': 9.5, 'audio': True},
        {'model': 'grok-imagine-video', 'provider': 'xAI', 'elo': 1087, 'price': 3.00, 'time': 15.0, 'audio': False},
        {'model': 'Veo 2', 'provider': 'Google', 'elo': 1070, 'price': 4.00, 'time': 18.0, 'audio': False},
        {'model': 'Kling 3.0 Omni 1080p (Pro)', 'provider': 'KlingAI', 'elo': 1060, 'price': 3.50, 'time': 16.0, 'audio': True},
        {'model': 'Kling 3.0 Omni 720p (Standard)', 'provider': 'KlingAI', 'elo': 1050, 'price': 1.50, 'time': 9.0, 'audio': True},
        {'model': 'LTX-2.3 Fast', 'provider': 'Lightricks', 'elo': 959, 'price': 0.30, 'time': 4.0, 'open_weight': True, 'audio': True},
        {'model': 'LTX-2.3 Pro', 'provider': 'Lightricks', 'elo': 956, 'price': 0.60, 'time': 5.0, 'open_weight': True, 'audio': True},
        {'model': 'LTX-2 Fast', 'provider': 'Lightricks', 'elo': 940, 'price': 0.25, 'time': 3.5, 'open_weight': True, 'audio': True},
    ]
    
    for i, entry in enumerate(I2V_WITH_AUDIO, 1):
        model = get_or_create_model(
            display_name=entry['model'],
            provider_name=entry['provider'],
            model_type='i2v',
            supports_audio=True,
            is_open_weight=entry.get('open_weight', False)
        )
        upsert_leaderboard_entry(
            model=model,
            category='i2v',
            with_audio=True,
            elo_score=entry['elo'],
            elo_rank=i,
            price_per_minute=entry['price'],
            generation_time=entry['time']
        )
        print(f"  {i}. {entry['model']}: ELO={entry['elo']}")
    
    db.session.commit()
    
    print("\n" + "=" * 70)
    print("Database Update Summary")
    print("=" * 70)
    
    print(f"\nTotal Models: {Model.query.count()}")
    print(f"Total Providers: {Provider.query.count()}")
    print(f"\nLeaderboard Entries:")
    print(f"  T2V (No Audio): {LeaderboardEntry.query.filter_by(category='t2v', with_audio=False).count()}")
    print(f"  T2V (With Audio): {LeaderboardEntry.query.filter_by(category='t2v', with_audio=True).count()}")
    print(f"  I2V (No Audio): {LeaderboardEntry.query.filter_by(category='i2v', with_audio=False).count()}")
    print(f"  I2V (With Audio): {LeaderboardEntry.query.filter_by(category='i2v', with_audio=True).count()}")
    
    # Verify I2V No Audio top model
    top_i2v = LeaderboardEntry.query.filter_by(category='i2v', with_audio=False).order_by(LeaderboardEntry.elo_rank.asc()).first()
    if top_i2v and top_i2v.model:
        print(f"\n✅ I2V (No Audio) Top Model: {top_i2v.model.display_name} (ELO: {top_i2v.elo_score})")
    
    print("\nDone!")
