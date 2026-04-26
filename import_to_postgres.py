#!/usr/bin/env python3
"""
数据导入脚本：将示例数据导入到 PostgreSQL 数据库
"""
import sys
from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry, CompareData, User

SAMPLE_DATA = {
    'providers': [
        {'name': 'alibaba', 'display_name': 'Alibaba', 'logo_url': None, 'website': None},
        {'name': 'bytedance_seed', 'display_name': 'ByteDance Seed', 'logo_url': None, 'website': None},
        {'name': 'klingai', 'display_name': 'KlingAI', 'logo_url': None, 'website': None},
        {'name': 'skywork_ai', 'display_name': 'Skywork AI', 'logo_url': None, 'website': None},
        {'name': 'xai', 'display_name': 'xAI', 'logo_url': None, 'website': None},
        {'name': 'vidu', 'display_name': 'Vidu', 'logo_url': None, 'website': None},
        {'name': 'google', 'display_name': 'Google', 'logo_url': None, 'website': None},
        {'name': 'pixverse', 'display_name': 'PixVerse', 'logo_url': None, 'website': None},
        {'name': 'runway', 'display_name': 'Runway', 'logo_url': None, 'website': None},
        {'name': 'luma_labs', 'display_name': 'Luma Labs', 'logo_url': None, 'website': None},
        {'name': 'minimax', 'display_name': 'MiniMax', 'logo_url': None, 'website': None},
        {'name': 'lightricks', 'display_name': 'Lightricks', 'logo_url': None, 'website': None},
        {'name': 'hugging_face', 'display_name': 'Hugging Face', 'logo_url': None, 'website': None},
        {'name': 'pika_art', 'display_name': 'Pika Art', 'logo_url': None, 'website': None},
        {'name': 'tencent', 'display_name': 'Tencent', 'logo_url': None, 'website': None},
        {'name': 'openai', 'display_name': 'OpenAI', 'logo_url': None, 'website': None},
        {'name': 'alibaba_ath', 'display_name': 'Alibaba ATH', 'logo_url': None, 'website': None},
        {'name': 'haiper', 'display_name': 'Haiper', 'logo_url': None, 'website': None},
        {'name': 'stepfun', 'display_name': 'StepFun', 'logo_url': None, 'website': None},
        {'name': 'z_ai', 'display_name': 'Z AI', 'logo_url': None, 'website': None},
        {'name': 'pruna_ai', 'display_name': 'Pruna AI', 'logo_url': None, 'website': None},
        {'name': 'moonvalley', 'display_name': 'Moonvalley', 'logo_url': None, 'website': None},
        {'name': 'genmo', 'display_name': 'Genmo', 'logo_url': None, 'website': None},
        {'name': 'leonardo_ai', 'display_name': 'Leonardo.Ai', 'logo_url': None, 'website': None},
        {'name': 'krea', 'display_name': 'Krea', 'logo_url': None, 'website': None},
    ],
    'models': [
        {'name': 'happy_horse_1_0', 'display_name': 'HappyHorse-1.0', 'provider_name': 'Alibaba ATH', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'dreamina_seedance_2_0_720p', 'display_name': 'Dreamina Seedance 2.0 720p', 'provider_name': 'ByteDance Seed', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'kling_3_0_1080p_pro', 'display_name': 'Kling 3.0 1080p (Pro)', 'provider_name': 'KlingAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'kling_3_0_720p_standard', 'display_name': 'Kling 3.0 720p (Standard)', 'provider_name': 'KlingAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'kling_3_0_omni_1080p_pro', 'display_name': 'Kling 3.0 Omni 1080p (Pro)', 'provider_name': 'KlingAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'kling_3_0_omni_720p_standard', 'display_name': 'Kling 3.0 Omni 720p (Standard)', 'provider_name': 'KlingAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'skyreels_v4', 'display_name': 'SkyReels V4', 'provider_name': 'Skywork AI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'vidu_q2', 'display_name': 'Vidu Q2', 'provider_name': 'Vidu', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'vidu_q3_pro', 'display_name': 'Vidu Q3 Pro', 'provider_name': 'Vidu', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'veo_2', 'display_name': 'Veo 2', 'provider_name': 'Google', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'pixverse_v6', 'display_name': 'PixVerse V6', 'provider_name': 'PixVerse', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'ltx_2_fast', 'display_name': 'LTX-2 Fast', 'provider_name': 'Lightricks', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': True},
        {'name': 'ltx_2_pro', 'display_name': 'LTX-2 Pro', 'provider_name': 'Lightricks', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': True},
        {'name': 'ltx_2_3_fast', 'display_name': 'LTX-2.3 Fast', 'provider_name': 'Lightricks', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': True},
        {'name': 'ltx_2_3_pro', 'display_name': 'LTX-2.3 Pro', 'provider_name': 'Lightricks', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': True},
        {'name': 'sora_2_december', 'display_name': 'Sora 2 (December)', 'provider_name': 'OpenAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'sora_2_pro', 'display_name': 'Sora 2 Pro', 'provider_name': 'OpenAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'wan_2_1_14b', 'display_name': 'Wan 2.1 14B', 'provider_name': 'Alibaba', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': False},
        {'name': 'wan_2_2_5b', 'display_name': 'Wan 2.2 5B', 'provider_name': 'Alibaba', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': False},
        {'name': 'wan_2_2_a14b', 'display_name': 'Wan 2.2 A14B', 'provider_name': 'Alibaba', 'model_type': 't2v', 'is_open_weight': True, 'supports_audio': False},
        {'name': 'wan_2_5_preview', 'display_name': 'Wan 2.5 Preview', 'provider_name': 'Alibaba', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'hunyuan_video_1_5', 'display_name': 'HunyuanVideo-1.5', 'provider_name': 'Tencent', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'hailuo_2_3', 'display_name': 'Hailuo 2.3', 'provider_name': 'MiniMax', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'p_video', 'display_name': 'P-Video', 'provider_name': 'Pika Art', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'seedance_1_0', 'display_name': 'Seedance 1.0', 'provider_name': 'ByteDance Seed', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'seedance_1_0_mini', 'display_name': 'Seedance 1.0 Mini', 'provider_name': 'ByteDance Seed', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'seedance_1_5_pro', 'display_name': 'Seedance 1.5 pro', 'provider_name': 'ByteDance Seed', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'grok_imagine_video', 'display_name': 'grok-imagine-video', 'provider_name': 'xAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'runway_gen_3_turbo', 'display_name': 'Runway Gen-3 Turbo', 'provider_name': 'Runway', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'runway_gen_3_alpha', 'display_name': 'Runway Gen-3 Alpha', 'provider_name': 'Runway', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'luma_ray_2', 'display_name': 'Luma Ray 2', 'provider_name': 'Luma Labs', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'luma_ray_1', 'display_name': 'Luma Ray 1', 'provider_name': 'Luma Labs', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'pika_3_5', 'display_name': 'Pika 3.5', 'provider_name': 'Pika Art', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'haiper_3_0', 'display_name': 'Haiper 3.0', 'provider_name': 'Haiper', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'stepflow_2_0', 'display_name': 'StepFlow 2.0', 'provider_name': 'StepFun', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'kling_2_5_standard', 'display_name': 'Kling 2.5 (Standard)', 'provider_name': 'KlingAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'kling_2_5_pro', 'display_name': 'Kling 2.5 (Pro)', 'provider_name': 'KlingAI', 'model_type': 't2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'kling_3_0_i2v_pro', 'display_name': 'Kling 3.0 (I2V Pro)', 'provider_name': 'KlingAI', 'model_type': 'i2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'kling_3_0_i2v_standard', 'display_name': 'Kling 3.0 (I2V Standard)', 'provider_name': 'KlingAI', 'model_type': 'i2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'kling_3_0_omni_i2v_pro', 'display_name': 'Kling 3.0 Omni (I2V Pro)', 'provider_name': 'KlingAI', 'model_type': 'i2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'kling_3_0_omni_i2v_standard', 'display_name': 'Kling 3.0 Omni (I2V Standard)', 'provider_name': 'KlingAI', 'model_type': 'i2v', 'is_open_weight': False, 'supports_audio': True},
        {'name': 'pixverse_v6_i2v', 'display_name': 'PixVerse V6 (I2V)', 'provider_name': 'PixVerse', 'model_type': 'i2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'luma_ray_2_i2v', 'display_name': 'Luma Ray 2 (I2V)', 'provider_name': 'Luma Labs', 'model_type': 'i2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'pika_3_5_i2v', 'display_name': 'Pika 3.5 (I2V)', 'provider_name': 'Pika Art', 'model_type': 'i2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'seedance_2_0_1080p_i2v', 'display_name': 'Seedance 2.0 1080p (I2V)', 'provider_name': 'ByteDance Seed', 'model_type': 'i2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'runway_gen_3_turbo_i2v', 'display_name': 'Runway Gen-3 Turbo (I2V)', 'provider_name': 'Runway', 'model_type': 'i2v', 'is_open_weight': False, 'supports_audio': False},
        {'name': 'wan_2_2_5b_i2v', 'display_name': 'Wan 2.2 5B (I2V)', 'provider_name': 'Alibaba', 'model_type': 'i2v', 'is_open_weight': True, 'supports_audio': False},
        {'name': 'ltx_2_i2v', 'display_name': 'LTX-2 (I2V)', 'provider_name': 'Lightricks', 'model_type': 'i2v', 'is_open_weight': True, 'supports_audio': False},
        {'name': 'ltx_2_3_i2v', 'display_name': 'LTX-2.3 (I2V)', 'provider_name': 'Lightricks', 'model_type': 'i2v', 'is_open_weight': True, 'supports_audio': False},
    ],
    'leaderboard_t2v_no_audio': [
        {'model_display': 'HappyHorse-1.0', 'elo_score': 1361, 'elo_rank': 1, 'price_per_minute': 2.50, 'generation_time': 12.5},
        {'model_display': 'Dreamina Seedance 2.0 720p', 'elo_score': 1268, 'elo_rank': 2, 'price_per_minute': 0.80, 'generation_time': 8.2},
        {'model_display': 'Kling 3.0 1080p (Pro)', 'elo_score': 1247, 'elo_rank': 3, 'price_per_minute': 3.00, 'generation_time': 15.0},
        {'model_display': 'SkyReels V4', 'elo_score': 1234, 'elo_rank': 4, 'price_per_minute': 1.20, 'generation_time': 9.5},
        {'model_display': 'Vidu Q2', 'elo_score': 1232, 'elo_rank': 5, 'price_per_minute': 1.50, 'generation_time': 10.0},
        {'model_display': 'Veo 2', 'elo_score': 1230, 'elo_rank': 6, 'price_per_minute': 4.00, 'generation_time': 18.0},
        {'model_display': 'PixVerse V6', 'elo_score': 1223, 'elo_rank': 7, 'price_per_minute': 0.60, 'generation_time': 6.5},
        {'model_display': 'Vidu Q3 Pro', 'elo_score': 1221, 'elo_rank': 8, 'price_per_minute': 2.00, 'generation_time': 11.0},
        {'model_display': 'Kling 3.0 720p (Standard)', 'elo_score': 1217, 'elo_rank': 9, 'price_per_minute': 1.00, 'generation_time': 7.8},
        {'model_display': 'Wan 2.5 Preview', 'elo_score': 1217, 'elo_rank': 10, 'price_per_minute': 0.90, 'generation_time': 8.0},
        {'model_display': 'HunyuanVideo-1.5', 'elo_score': 1216, 'elo_rank': 11, 'price_per_minute': 1.80, 'generation_time': 10.5},
        {'model_display': 'Hailuo 2.3', 'elo_score': 1212, 'elo_rank': 12, 'price_per_minute': 1.60, 'generation_time': 9.8},
        {'model_display': 'P-Video', 'elo_score': 1212, 'elo_rank': 13, 'price_per_minute': 0.50, 'generation_time': 5.5},
        {'model_display': 'Seedance 1.5 pro', 'elo_score': 1208, 'elo_rank': 14, 'price_per_minute': 1.10, 'generation_time': 8.5},
        {'model_display': 'Seedance 1.0', 'elo_score': 1207, 'elo_rank': 15, 'price_per_minute': 0.70, 'generation_time': 6.0},
        {'model_display': 'Sora 2 (December)', 'elo_score': 1205, 'elo_rank': 16, 'price_per_minute': 5.00, 'generation_time': 20.0},
        {'model_display': 'Sora 2 Pro', 'elo_score': 1200, 'elo_rank': 17, 'price_per_minute': 6.00, 'generation_time': 22.0},
        {'model_display': 'Runway Gen-3 Turbo', 'elo_score': 1190, 'elo_rank': 18, 'price_per_minute': 2.00, 'generation_time': 14.0},
        {'model_display': 'Luma Ray 2', 'elo_score': 1185, 'elo_rank': 19, 'price_per_minute': 2.20, 'generation_time': 13.0},
        {'model_display': 'Pika 3.5', 'elo_score': 1180, 'elo_rank': 20, 'price_per_minute': 1.50, 'generation_time': 12.0},
    ],
    'leaderboard_t2v_with_audio': [
        {'model_display': 'HappyHorse-1.0', 'elo_score': 1225, 'elo_rank': 1, 'price_per_minute': 2.50, 'generation_time': 12.5},
        {'model_display': 'Dreamina Seedance 2.0 720p', 'elo_score': 1221, 'elo_rank': 2, 'price_per_minute': 0.80, 'generation_time': 8.2},
        {'model_display': 'SkyReels V4', 'elo_score': 1135, 'elo_rank': 3, 'price_per_minute': 1.20, 'generation_time': 9.5},
        {'model_display': 'Kling 3.0 Omni 1080p (Pro)', 'elo_score': 1101, 'elo_rank': 4, 'price_per_minute': 3.50, 'generation_time': 16.0},
        {'model_display': 'Kling 3.0 Omni 720p (Standard)', 'elo_score': 1099, 'elo_rank': 5, 'price_per_minute': 1.50, 'generation_time': 9.0},
        {'model_display': 'LTX-2.3 Fast', 'elo_score': 970, 'elo_rank': 6, 'price_per_minute': 0.30, 'generation_time': 4.0},
        {'model_display': 'LTX-2.3 Pro', 'elo_score': 951, 'elo_rank': 7, 'price_per_minute': 0.60, 'generation_time': 5.0},
        {'model_display': 'LTX-2 Fast', 'elo_score': 933, 'elo_rank': 8, 'price_per_minute': 0.25, 'generation_time': 3.5},
        {'model_display': 'LTX-2 Pro', 'elo_score': 863, 'elo_rank': 9, 'price_per_minute': 0.50, 'generation_time': 4.5},
    ],
    'leaderboard_i2v_no_audio': [
        {'model_display': 'Kling 3.0 (I2V Pro)', 'elo_score': 1350, 'elo_rank': 1, 'price_per_minute': 3.00, 'generation_time': 14.0},
        {'model_display': 'PixVerse V6 (I2V)', 'elo_score': 1280, 'elo_rank': 2, 'price_per_minute': 0.70, 'generation_time': 7.0},
        {'model_display': 'Luma Ray 2 (I2V)', 'elo_score': 1270, 'elo_rank': 3, 'price_per_minute': 2.00, 'generation_time': 12.0},
        {'model_display': 'Pika 3.5 (I2V)', 'elo_score': 1260, 'elo_rank': 4, 'price_per_minute': 1.40, 'generation_time': 11.0},
        {'model_display': 'Kling 3.0 (I2V Standard)', 'elo_score': 1255, 'elo_rank': 5, 'price_per_minute': 1.00, 'generation_time': 8.0},
        {'model_display': 'Seedance 2.0 1080p (I2V)', 'elo_score': 1250, 'elo_rank': 6, 'price_per_minute': 1.00, 'generation_time': 9.0},
        {'model_display': 'Runway Gen-3 Turbo (I2V)', 'elo_score': 1240, 'elo_rank': 7, 'price_per_minute': 1.80, 'generation_time': 13.0},
        {'model_display': 'Wan 2.2 5B (I2V)', 'elo_score': 1180, 'elo_rank': 8, 'price_per_minute': 0.20, 'generation_time': 3.0},
        {'model_display': 'LTX-2 (I2V)', 'elo_score': 1150, 'elo_rank': 9, 'price_per_minute': 0.25, 'generation_time': 3.5},
        {'model_display': 'LTX-2.3 (I2V)', 'elo_score': 1140, 'elo_rank': 10, 'price_per_minute': 0.30, 'generation_time': 4.0},
    ],
    'leaderboard_i2v_with_audio': [
        {'model_display': 'Kling 3.0 Omni (I2V Pro)', 'elo_score': 1120, 'elo_rank': 1, 'price_per_minute': 3.50, 'generation_time': 15.0},
        {'model_display': 'Kling 3.0 Omni (I2V Standard)', 'elo_score': 1100, 'elo_rank': 2, 'price_per_minute': 1.50, 'generation_time': 10.0},
    ],
}

def get_or_create_provider(provider_name: str) -> Provider:
    """获取或创建提供商"""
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

def get_model_by_display_name(display_name: str) -> Model:
    """根据显示名称获取模型"""
    return Model.query.filter_by(display_name=display_name).first()

def create_admin_user():
    """创建管理员用户"""
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(
            username='admin',
            email='admin@example.com',
            is_admin=True,
            is_active=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("  - Created admin user")


def import_sample_data():
    """导入示例数据"""
    print("导入示例数据...")
    
    print("  - 导入提供商...")
    for p_data in SAMPLE_DATA['providers']:
        existing = Provider.query.filter_by(name=p_data['name']).first()
        if not existing:
            provider = Provider(
                name=p_data['name'],
                display_name=p_data['display_name'],
                logo_url=p_data.get('logo_url'),
                website=p_data.get('website')
            )
            db.session.add(provider)
    db.session.commit()
    
    print("  - 导入模型...")
    for m_data in SAMPLE_DATA['models']:
        existing = Model.query.filter_by(name=m_data['name']).first()
        if not existing:
            provider = get_or_create_provider(m_data['provider_name'])
            model = Model(
                provider_id=provider.id,
                name=m_data['name'],
                display_name=m_data['display_name'],
                model_type=m_data.get('model_type', 't2v'),
                is_open_weight=m_data.get('is_open_weight', False),
                supports_audio=m_data.get('supports_audio', False)
            )
            db.session.add(model)
    db.session.commit()
    
    print("  - 导入 T2V 无音频排行榜...")
    for entry in SAMPLE_DATA['leaderboard_t2v_no_audio']:
        model = get_model_by_display_name(entry['model_display'])
        if model:
            existing = LeaderboardEntry.query.filter_by(
                model_id=model.id,
                category='t2v',
                with_audio=False
            ).first()
            if not existing:
                new_entry = LeaderboardEntry(
                    model_id=model.id,
                    category='t2v',
                    with_audio=False,
                    elo_score=entry.get('elo_score'),
                    elo_rank=entry.get('elo_rank'),
                    generation_time=entry.get('generation_time'),
                    price_per_minute=entry.get('price_per_minute')
                )
                db.session.add(new_entry)
    db.session.commit()
    
    print("  - 导入 T2V 有音频排行榜...")
    for entry in SAMPLE_DATA['leaderboard_t2v_with_audio']:
        model = get_model_by_display_name(entry['model_display'])
        if model:
            existing = LeaderboardEntry.query.filter_by(
                model_id=model.id,
                category='t2v',
                with_audio=True
            ).first()
            if not existing:
                new_entry = LeaderboardEntry(
                    model_id=model.id,
                    category='t2v',
                    with_audio=True,
                    elo_score=entry.get('elo_score'),
                    elo_rank=entry.get('elo_rank'),
                    generation_time=entry.get('generation_time'),
                    price_per_minute=entry.get('price_per_minute')
                )
                db.session.add(new_entry)
    db.session.commit()
    
    print("  - 导入 I2V 无音频排行榜...")
    for entry in SAMPLE_DATA['leaderboard_i2v_no_audio']:
        model = get_model_by_display_name(entry['model_display'])
        if model:
            existing = LeaderboardEntry.query.filter_by(
                model_id=model.id,
                category='i2v',
                with_audio=False
            ).first()
            if not existing:
                new_entry = LeaderboardEntry(
                    model_id=model.id,
                    category='i2v',
                    with_audio=False,
                    elo_score=entry.get('elo_score'),
                    elo_rank=entry.get('elo_rank'),
                    generation_time=entry.get('generation_time'),
                    price_per_minute=entry.get('price_per_minute')
                )
                db.session.add(new_entry)
    db.session.commit()
    
    print("  - 导入 I2V 有音频排行榜...")
    for entry in SAMPLE_DATA['leaderboard_i2v_with_audio']:
        model = get_model_by_display_name(entry['model_display'])
        if model:
            existing = LeaderboardEntry.query.filter_by(
                model_id=model.id,
                category='i2v',
                with_audio=True
            ).first()
            if not existing:
                new_entry = LeaderboardEntry(
                    model_id=model.id,
                    category='i2v',
                    with_audio=True,
                    elo_score=entry.get('elo_score'),
                    elo_rank=entry.get('elo_rank'),
                    generation_time=entry.get('generation_time'),
                    price_per_minute=entry.get('price_per_minute')
                )
                db.session.add(new_entry)
    db.session.commit()
    
    # 创建管理员用户
    create_admin_user()
    
    print("示例数据导入完成！")
    print(f"\n统计:")
    print(f"  - 提供商: {Provider.query.count()}")
    print(f"  - 模型: {Model.query.count()}")
    print(f"  - T2V (无音频): {LeaderboardEntry.query.filter_by(category='t2v', with_audio=False).count()}")
    print(f"  - T2V (有音频): {LeaderboardEntry.query.filter_by(category='t2v', with_audio=True).count()}")
    print(f"  - I2V (无音频): {LeaderboardEntry.query.filter_by(category='i2v', with_audio=False).count()}")
    print(f"  - I2V (有音频): {LeaderboardEntry.query.filter_by(category='i2v', with_audio=True).count()}")
    print(f"  - 用户: {User.query.count()}")

if __name__ == '__main__':
    app = create_app('development')
    
    with app.app_context():
        # 创建数据库表
        print("创建数据库表...")
        db.create_all()
        
        # 导入数据
        import_sample_data()
        
        print("\n导入完成！")