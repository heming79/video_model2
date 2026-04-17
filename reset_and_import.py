import sys
sys.path.insert(0, '.')

from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry, CompareData

app = create_app('development')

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
    {'model': 'Hailuo 02 Pro', 'provider': 'MiniMax', 'elo': 1175, 'price': 1.40, 'time': 11.0, 'audio': False},
    {'model': 'Hailuo 02 Standard', 'provider': 'MiniMax', 'elo': 1170, 'price': 1.20, 'time': 10.0, 'audio': False},
    {'model': 'Hailuo 02 Fast', 'provider': 'MiniMax', 'elo': 1165, 'price': 1.00, 'time': 8.0, 'audio': False},
    {'model': 'Kling 2.6 Pro (January)', 'provider': 'KlingAI', 'elo': 1160, 'price': 2.50, 'time': 13.0, 'audio': False},
    {'model': 'Kling 2.6 Standard (January)', 'provider': 'KlingAI', 'elo': 1155, 'price': 1.50, 'time': 10.0, 'audio': False},
    {'model': 'Veo 3.1', 'provider': 'Google', 'elo': 1150, 'price': 4.50, 'time': 19.0, 'audio': False},
    {'model': 'Veo 3.1 Preview', 'provider': 'Google', 'elo': 1145, 'price': 3.50, 'time': 16.0, 'audio': False},
    {'model': 'Veo 3.1 Fast Preview', 'provider': 'Google', 'elo': 1140, 'price': 3.00, 'time': 14.0, 'audio': False},
    {'model': 'Veo 3.1 Fast', 'provider': 'Google', 'elo': 1135, 'price': 2.50, 'time': 12.0, 'audio': False},
]

T2V_WITH_AUDIO = [
    {'model': 'HappyHorse-1.0', 'provider': 'Alibaba ATH', 'elo': 1225, 'price': 2.50, 'time': 12.5, 'audio': True},
    {'model': 'Dreamina Seedance 2.0 720p', 'provider': 'ByteDance Seed', 'elo': 1221, 'price': 0.80, 'time': 8.2, 'audio': True},
    {'model': 'SkyReels V4', 'provider': 'Skywork AI', 'elo': 1135, 'price': 1.20, 'time': 9.5, 'audio': True},
    {'model': 'Kling 3.0 Omni 1080p (Pro)', 'provider': 'KlingAI', 'elo': 1101, 'price': 3.50, 'time': 16.0, 'audio': True},
    {'model': 'Kling 3.0 Omni 720p (Standard)', 'provider': 'KlingAI', 'elo': 1099, 'price': 1.50, 'time': 9.0, 'audio': True},
    {'model': 'LTX-2.3 Fast', 'provider': 'Lightricks', 'elo': 970, 'price': 0.30, 'time': 4.0, 'audio': True, 'open_weight': True},
    {'model': 'LTX-2.3 Pro', 'provider': 'Lightricks', 'elo': 951, 'price': 0.60, 'time': 5.0, 'audio': True, 'open_weight': True},
    {'model': 'LTX-2 Fast', 'provider': 'Lightricks', 'elo': 933, 'price': 0.25, 'time': 3.5, 'audio': True, 'open_weight': True},
    {'model': 'LTX-2 Pro', 'provider': 'Lightricks', 'elo': 863, 'price': 0.50, 'time': 4.5, 'audio': True, 'open_weight': True},
]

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
    {'model': 'Veo 3.1 Fast', 'provider': 'Google', 'elo': 1215, 'price': 2.50, 'time': 12.0, 'audio': False},
    {'model': 'Kling 2.6 Standard (January)', 'provider': 'KlingAI', 'elo': 1210, 'price': 1.50, 'time': 10.0, 'audio': False},
    {'model': 'PixVerse V5.5', 'provider': 'PixVerse', 'elo': 1205, 'price': 0.55, 'time': 6.0, 'audio': False},
    {'model': 'Kling 3.0 (I2V Pro)', 'provider': 'KlingAI', 'elo': 1200, 'price': 3.00, 'time': 14.0, 'audio': False},
    {'model': 'Runway Gen-4.5', 'provider': 'Runway', 'elo': 1195, 'price': 2.50, 'time': 15.0, 'audio': False},
    {'model': 'GenFlare 2.0', 'provider': 'MiniMax', 'elo': 1191, 'price': 1.20, 'time': 9.0, 'audio': False},
    {'model': 'Hailuo 02 0616', 'provider': 'MiniMax', 'elo': 1188, 'price': 1.10, 'time': 8.5, 'audio': False},
    {'model': 'Veo 3.1 Fast Preview', 'provider': 'Google', 'elo': 1185, 'price': 2.00, 'time': 10.0, 'audio': False},
    {'model': 'Veo 3.1 Preview', 'provider': 'Google', 'elo': 1182, 'price': 3.00, 'time': 14.0, 'audio': False},
    {'model': 'Kling 3.0 Omni 720p (Standard)', 'provider': 'KlingAI', 'elo': 1179, 'price': 1.50, 'time': 9.0, 'audio': True},
    {'model': 'GenFlare', 'provider': 'MiniMax', 'elo': 1176, 'price': 1.00, 'time': 8.0, 'audio': False},
    {'model': 'LTX-2 Pro', 'provider': 'Lightricks', 'elo': 1191, 'price': 0.50, 'time': 4.5, 'audio': False, 'open_weight': True},
    {'model': 'LTX-2 Fast', 'provider': 'Lightricks', 'elo': 1176, 'price': 0.25, 'time': 3.5, 'audio': False, 'open_weight': True},
    {'model': 'Avenger 0.5 Pro', 'provider': 'Pruna AI', 'elo': 1168, 'price': 0.80, 'time': 6.0, 'audio': False},
    {'model': 'LTX-2.3', 'provider': 'Lightricks', 'elo': 1160, 'price': 0.30, 'time': 4.0, 'audio': False, 'open_weight': True},
    {'model': 'PixVerse V5', 'provider': 'PixVerse', 'elo': 1155, 'price': 0.50, 'time': 5.5, 'audio': False},
    {'model': 'Wan 2.2 5B (I2V)', 'provider': 'Alibaba', 'elo': 1150, 'price': 0.20, 'time': 3.0, 'audio': False, 'open_weight': True},
    {'model': 'TeleVideo 2.0', 'provider': 'TeleAI', 'elo': 1145, 'price': 0.90, 'time': 7.0, 'audio': False},
    {'model': 'Kling 2.6 Pro (January)', 'provider': 'KlingAI', 'elo': 1140, 'price': 2.50, 'time': 13.0, 'audio': False},
    {'model': 'LTX-2 (I2V)', 'provider': 'Lightricks', 'elo': 1140, 'price': 0.25, 'time': 3.5, 'audio': False, 'open_weight': True},
    {'model': 'Seedance 1.5 pro', 'provider': 'ByteDance Seed', 'elo': 1135, 'price': 1.10, 'time': 8.5, 'audio': False},
    {'model': 'Veo 3.1', 'provider': 'Google', 'elo': 1130, 'price': 4.50, 'time': 19.0, 'audio': False},
    {'model': 'Wan 2.1 14B', 'provider': 'Alibaba', 'elo': 1130, 'price': 0.25, 'time': 3.5, 'audio': False, 'open_weight': True},
    {'model': 'Kling 2.6 Pro (December)', 'provider': 'KlingAI', 'elo': 1125, 'price': 2.50, 'time': 13.0, 'audio': False},
    {'model': 'PixVerse V5.6 (January)', 'provider': 'PixVerse', 'elo': 1120, 'price': 0.55, 'time': 6.0, 'audio': False},
    {'model': 'Hailuo 02 Pro', 'provider': 'MiniMax', 'elo': 1115, 'price': 1.40, 'time': 11.0, 'audio': False},
    {'model': 'Kling 3.0 (I2V Standard)', 'provider': 'KlingAI', 'elo': 1110, 'price': 1.00, 'time': 8.0, 'audio': False},
    {'model': 'Wan 2.5 Preview (I2V)', 'provider': 'Alibaba', 'elo': 1105, 'price': 0.90, 'time': 8.0, 'audio': False},
    {'model': 'Hailuo 2.3 Fast', 'provider': 'MiniMax', 'elo': 1100, 'price': 1.50, 'time': 10.0, 'audio': False},
    {'model': 'PixVerse V6 (I2V)', 'provider': 'PixVerse', 'elo': 1100, 'price': 0.70, 'time': 7.0, 'audio': False},
    {'model': 'Seedance 1.0', 'provider': 'ByteDance Seed', 'elo': 1095, 'price': 0.70, 'time': 6.0, 'audio': False},
    {'model': 'Hailuo 02 Standard', 'provider': 'MiniMax', 'elo': 1090, 'price': 1.20, 'time': 10.0, 'audio': False},
    {'model': 'Avenger 0.5', 'provider': 'Pruna AI', 'elo': 1085, 'price': 0.70, 'time': 5.5, 'audio': False},
    {'model': 'Veo 3 Preview', 'provider': 'Google', 'elo': 1080, 'price': 3.50, 'time': 16.0, 'audio': False},
    {'model': 'Vidu Q3 Pro (I2V)', 'provider': 'Vidu', 'elo': 1075, 'price': 2.00, 'time': 11.0, 'audio': False},
    {'model': 'Vidu Q2 Turbo', 'provider': 'Vidu', 'elo': 1070, 'price': 1.20, 'time': 8.5, 'audio': False},
    {'model': 'Vidu Q2 Pro', 'provider': 'Vidu', 'elo': 1065, 'price': 1.50, 'time': 10.0, 'audio': False},
    {'model': 'Veo 3', 'provider': 'Google', 'elo': 1060, 'price': 4.00, 'time': 18.0, 'audio': False},
    {'model': 'Ray 3', 'provider': 'Luma Labs', 'elo': 1055, 'price': 2.20, 'time': 13.0, 'audio': False},
    {'model': 'Wan 2.6', 'provider': 'Alibaba', 'elo': 1050, 'price': 0.80, 'time': 7.5, 'audio': False},
    {'model': 'Kling 2.1 Master', 'provider': 'KlingAI', 'elo': 1045, 'price': 2.00, 'time': 12.0, 'audio': False},
    {'model': 'Pika 2.5', 'provider': 'Pika Art', 'elo': 1040, 'price': 1.00, 'time': 9.0, 'audio': False},
    {'model': 'Hailuo 02 Fast', 'provider': 'MiniMax', 'elo': 1035, 'price': 1.00, 'time': 8.0, 'audio': False},
    {'model': 'LTX-2 Pro (I2V)', 'provider': 'Lightricks', 'elo': 1030, 'price': 0.50, 'time': 4.5, 'audio': False, 'open_weight': True},
    {'model': 'Kling 2.1 Pro', 'provider': 'KlingAI', 'elo': 1025, 'price': 1.80, 'time': 11.0, 'audio': False},
    {'model': 'LTX-2 Fast (I2V)', 'provider': 'Lightricks', 'elo': 1020, 'price': 0.25, 'time': 3.5, 'audio': False, 'open_weight': True},
    {'model': 'Kling 2.1 Standard', 'provider': 'KlingAI', 'elo': 1015, 'price': 1.20, 'time': 9.0, 'audio': False},
    {'model': 'Kling 2.0', 'provider': 'KlingAI', 'elo': 1010, 'price': 1.50, 'time': 10.0, 'audio': False},
    {'model': 'LTX-2.3 Fast (I2V)', 'provider': 'Lightricks', 'elo': 1005, 'price': 0.30, 'time': 4.0, 'audio': False, 'open_weight': True},
    {'model': 'Midjourney V1', 'provider': 'Midjourney', 'elo': 1000, 'price': 3.00, 'time': 15.0, 'audio': False},
    {'model': 'LTX-2.3 Pro (I2V)', 'provider': 'Lightricks', 'elo': 995, 'price': 0.60, 'time': 5.0, 'audio': False, 'open_weight': True},
    {'model': 'Vivago 2.0', 'provider': 'HiDream', 'elo': 990, 'price': 1.00, 'time': 8.0, 'audio': False},
    {'model': 'PixVerse V4.5', 'provider': 'PixVerse', 'elo': 985, 'price': 0.45, 'time': 5.0, 'audio': False},
    {'model': 'Seedance 1.0 Mini', 'provider': 'ByteDance Seed', 'elo': 980, 'price': 0.50, 'time': 5.0, 'audio': False},
    {'model': 'Kling 1.6 Pro', 'provider': 'KlingAI', 'elo': 975, 'price': 1.20, 'time': 9.0, 'audio': False},
    {'model': 'P-Video (I2V)', 'provider': 'Pika Art', 'elo': 970, 'price': 0.50, 'time': 5.5, 'audio': False},
    {'model': 'HunyuanVideo-1.5 (Fal)', 'provider': 'Tencent', 'elo': 965, 'price': 1.80, 'time': 10.5, 'audio': False},
    {'model': 'Wan 2.2 A14B', 'provider': 'Alibaba', 'elo': 960, 'price': 0.40, 'time': 4.0, 'audio': False, 'open_weight': True},
    {'model': 'Runway Gen 4', 'provider': 'Runway', 'elo': 955, 'price': 2.20, 'time': 14.0, 'audio': False},
    {'model': 'LTX Video v0.9.7 13B', 'provider': 'Lightricks', 'elo': 950, 'price': 0.20, 'time': 3.0, 'audio': False, 'open_weight': True},
    {'model': 'Vidu Q1', 'provider': 'Vidu', 'elo': 945, 'price': 1.20, 'time': 9.0, 'audio': False},
    {'model': 'Motion 2.0', 'provider': 'Moonvalley', 'elo': 940, 'price': 0.80, 'time': 6.5, 'audio': False},
    {'model': 'Marey', 'provider': 'Leonardo.Ai', 'elo': 935, 'price': 1.00, 'time': 8.0, 'audio': False},
    {'model': 'Pika 2.2', 'provider': 'Pika Art', 'elo': 930, 'price': 0.80, 'time': 7.0, 'audio': False},
    {'model': 'Runway Gen 3 Alpha Turbo', 'provider': 'Runway', 'elo': 925, 'price': 1.50, 'time': 10.0, 'audio': False},
    {'model': 'Wan 2.1 14B (I2V)', 'provider': 'Alibaba', 'elo': 920, 'price': 0.25, 'time': 3.5, 'audio': False, 'open_weight': True},
    {'model': 'Runway Gen 3 Alpha', 'provider': 'Runway', 'elo': 915, 'price': 1.80, 'time': 12.0, 'audio': False},
    {'model': 'Wan 2.2 5B', 'provider': 'Alibaba', 'elo': 910, 'price': 0.20, 'time': 3.0, 'audio': False, 'open_weight': True},
    {'model': 'Sora', 'provider': 'OpenAI', 'elo': 905, 'price': 4.00, 'time': 18.0, 'audio': False},
    {'model': 'Hunyuan Video (Fal)', 'provider': 'Tencent', 'elo': 900, 'price': 1.50, 'time': 10.0, 'audio': False},
]

I2V_WITH_AUDIO = [
    {'model': 'Dreamina Seedance 2.0 720p', 'provider': 'ByteDance Seed', 'elo': 1176, 'price': 0.80, 'time': 8.2, 'audio': True},
    {'model': 'HappyHorse-1.0', 'provider': 'Alibaba ATH', 'elo': 1165, 'price': 2.50, 'time': 12.5, 'audio': True},
    {'model': 'SkyReels V4', 'provider': 'Skywork AI', 'elo': 1087, 'price': 1.20, 'time': 9.5, 'audio': True},
    {'model': 'grok-imagine-video', 'provider': 'xAI', 'elo': 1087, 'price': 3.00, 'time': 15.0, 'audio': False},
    {'model': 'Veo 2', 'provider': 'Google', 'elo': 1070, 'price': 4.00, 'time': 18.0, 'audio': False},
    {'model': 'Kling 3.0 Omni 1080p (Pro)', 'provider': 'KlingAI', 'elo': 1060, 'price': 3.50, 'time': 16.0, 'audio': True},
    {'model': 'Kling 3.0 Omni 720p (Standard)', 'provider': 'KlingAI', 'elo': 1050, 'price': 1.50, 'time': 9.0, 'audio': True},
    {'model': 'LTX-2.3 Fast', 'provider': 'Lightricks', 'elo': 959, 'price': 0.30, 'time': 4.0, 'audio': True, 'open_weight': True},
    {'model': 'LTX-2.3 Pro', 'provider': 'Lightricks', 'elo': 956, 'price': 0.60, 'time': 5.0, 'audio': True, 'open_weight': True},
    {'model': 'LTX-2 Fast', 'provider': 'Lightricks', 'elo': 940, 'price': 0.25, 'time': 3.5, 'audio': True, 'open_weight': True},
    {'model': 'LTX-2 Pro', 'provider': 'Lightricks', 'elo': 930, 'price': 0.50, 'time': 4.5, 'audio': True, 'open_weight': True},
    {'model': 'Kling 3.0 Omni (I2V Pro)', 'provider': 'KlingAI', 'elo': 920, 'price': 3.50, 'time': 15.0, 'audio': True},
]

def get_or_create_provider(provider_name):
    provider = Provider.query.filter_by(display_name=provider_name).first()
    if provider:
        return provider
    provider = Provider(
        name=provider_name.lower().replace(' ', '_'),
        display_name=provider_name
    )
    db.session.add(provider)
    db.session.commit()
    return provider

def get_or_create_model(display_name, provider_name, model_type='t2v', supports_audio=False, is_open_weight=False):
    model = Model.query.filter_by(display_name=display_name).first()
    if model:
        return model
    provider = get_or_create_provider(provider_name)
    model = Model(
        provider_id=provider.id,
        name=display_name.lower().replace(' ', '_').replace('-', '_').replace('.', '_').replace('(', '').replace(')', ''),
        display_name=display_name,
        version=None,
        model_type=model_type,
        is_open_weight=is_open_weight,
        supports_audio=supports_audio,
        thumbnail_url=None,
        description=None,
    )
    db.session.add(model)
    db.session.commit()
    return model

def create_leaderboard_entry(model, category, with_audio, elo_score, elo_rank, price_per_minute, generation_time):
    entry = LeaderboardEntry(
        model_id=model.id,
        category=category,
        with_audio=with_audio,
        elo_score=elo_score,
        elo_rank=elo_rank,
        generation_time=generation_time,
        price_per_minute=price_per_minute,
    )
    db.session.add(entry)

with app.app_context():
    print("=" * 70)
    print("RESETTING AND REIMPORTING ALL DATA FROM SOURCE WEBSITE")
    print("=" * 70)
    
    print("\n1. Deleting all existing data...")
    db.session.query(CompareData).delete()
    db.session.query(LeaderboardEntry).delete()
    db.session.query(Model).delete()
    db.session.query(Provider).delete()
    db.session.commit()
    print("   All data deleted.")
    
    print("\n2. Importing T2V (No Audio) data...")
    for i, entry in enumerate(T2V_NO_AUDIO, 1):
        model = get_or_create_model(
            display_name=entry['model'],
            provider_name=entry['provider'],
            model_type='t2v',
            supports_audio=entry.get('audio', False),
            is_open_weight=entry.get('open_weight', False)
        )
        create_leaderboard_entry(
            model=model,
            category='t2v',
            with_audio=False,
            elo_score=entry['elo'],
            elo_rank=i,
            price_per_minute=entry['price'],
            generation_time=entry['time']
        )
        print(f"   {i}. {entry['model']}: ELO={entry['elo']}")
    db.session.commit()
    
    print("\n3. Importing T2V (With Audio) data...")
    for i, entry in enumerate(T2V_WITH_AUDIO, 1):
        model = get_or_create_model(
            display_name=entry['model'],
            provider_name=entry['provider'],
            model_type='t2v',
            supports_audio=entry.get('audio', True),
            is_open_weight=entry.get('open_weight', False)
        )
        create_leaderboard_entry(
            model=model,
            category='t2v',
            with_audio=True,
            elo_score=entry['elo'],
            elo_rank=i,
            price_per_minute=entry['price'],
            generation_time=entry['time']
        )
        print(f"   {i}. {entry['model']}: ELO={entry['elo']}")
    db.session.commit()
    
    print("\n4. Importing I2V (No Audio) data...")
    print("   IMPORTANT: HappyHorse-1.0 is #1 with ELO 1398!")
    for i, entry in enumerate(I2V_NO_AUDIO, 1):
        model = get_or_create_model(
            display_name=entry['model'],
            provider_name=entry['provider'],
            model_type='i2v',
            supports_audio=entry.get('audio', False),
            is_open_weight=entry.get('open_weight', False)
        )
        create_leaderboard_entry(
            model=model,
            category='i2v',
            with_audio=False,
            elo_score=entry['elo'],
            elo_rank=i,
            price_per_minute=entry['price'],
            generation_time=entry['time']
        )
        print(f"   {i}. {entry['model']}: ELO={entry['elo']}")
    db.session.commit()
    
    print("\n5. Importing I2V (With Audio) data...")
    for i, entry in enumerate(I2V_WITH_AUDIO, 1):
        model = get_or_create_model(
            display_name=entry['model'],
            provider_name=entry['provider'],
            model_type='i2v',
            supports_audio=entry.get('audio', True),
            is_open_weight=entry.get('open_weight', False)
        )
        create_leaderboard_entry(
            model=model,
            category='i2v',
            with_audio=True,
            elo_score=entry['elo'],
            elo_rank=i,
            price_per_minute=entry['price'],
            generation_time=entry['time']
        )
        print(f"   {i}. {entry['model']}: ELO={entry['elo']}")
    db.session.commit()
    
    print("\n" + "=" * 70)
    print("IMPORT COMPLETE!")
    print("=" * 70)
    
    print(f"\nSummary:")
    print(f"  Providers: {Provider.query.count()}")
    print(f"  Models: {Model.query.count()}")
    print(f"  T2V (No Audio): {LeaderboardEntry.query.filter_by(category='t2v', with_audio=False).count()}")
    print(f"  T2V (With Audio): {LeaderboardEntry.query.filter_by(category='t2v', with_audio=True).count()}")
    print(f"  I2V (No Audio): {LeaderboardEntry.query.filter_by(category='i2v', with_audio=False).count()}")
    print(f"  I2V (With Audio): {LeaderboardEntry.query.filter_by(category='i2v', with_audio=True).count()}")
    
    top_i2v = LeaderboardEntry.query.filter_by(category='i2v', with_audio=False).order_by(LeaderboardEntry.elo_rank.asc()).first()
    if top_i2v and top_i2v.model:
        print(f"\n✅ I2V (No Audio) Top Model: {top_i2v.model.display_name} (ELO: {top_i2v.elo_score})")
    
    print("\nDone!")
