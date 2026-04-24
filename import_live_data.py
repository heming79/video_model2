import sys
from datetime import datetime
from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry

EXPECTED_COUNTS = {
    't2v_no_audio': 80,
    't2v_with_audio': 25,
    'i2v_no_audio': 74,
    'i2v_with_audio': 23,
}

T2V_NO_AUDIO_DATA = [
    {'rank': 1, 'provider': 'Alibaba ATH', 'model': 'HappyHorse-1.0', 'elo': 1361, 'price': None, 'released': 'Apr 2026', 'open_weight': False},
    {'rank': 2, 'provider': 'ByteDance Seed', 'model': 'Dreamina Seedance 2.0 720p', 'elo': 1268, 'price': None, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 3, 'provider': 'KlingAI', 'model': 'Kling 3.0 1080p (Pro)', 'elo': 1247, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 4, 'provider': 'Skywork AI', 'model': 'SkyReels V4', 'elo': 1234, 'price': 7.20, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 5, 'provider': 'xAI', 'model': 'grok-imagine-video', 'elo': 1232, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 6, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 1080p (Pro)', 'elo': 1230, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 7, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 720p (Standard)', 'elo': 1223, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 8, 'provider': 'Google', 'model': 'Veo 3.1 Preview', 'elo': 1222, 'price': 12.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 9, 'provider': 'Vidu', 'model': 'Vidu Q3 Pro', 'elo': 1221, 'price': 9.60, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 10, 'provider': 'Google', 'model': 'Veo 3', 'elo': 1217, 'price': 12.00, 'released': 'Jul 2025', 'open_weight': False},
    {'rank': 11, 'provider': 'PixVerse', 'model': 'PixVerse V5.6', 'elo': 1217, 'price': 9.00, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 12, 'provider': 'Google', 'model': 'Veo 3 Preview', 'elo': 1217, 'price': 30.00, 'released': 'May 2025', 'open_weight': False},
    {'rank': 13, 'provider': 'Runway', 'model': 'Runway Gen-4.5', 'elo': 1216, 'price': None, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 14, 'provider': 'Google', 'model': 'Veo 3.1 Fast Preview', 'elo': 1216, 'price': 6.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 15, 'provider': 'PixVerse', 'model': 'PixVerse V6', 'elo': 1212, 'price': 5.40, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 16, 'provider': 'KlingAI', 'model': 'Kling 3.0 720p (Standard)', 'elo': 1212, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 17, 'provider': 'Google', 'model': 'Veo 3.1', 'elo': 1208, 'price': 12.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 18, 'provider': 'KlingAI', 'model': 'Kling 2.5 Turbo 1080p', 'elo': 1207, 'price': 4.20, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 19, 'provider': 'Google', 'model': 'Veo 3.1 Fast', 'elo': 1205, 'price': 6.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 20, 'provider': 'KlingAI', 'model': 'Kling O1 Pro (January)', 'elo': 1203, 'price': 10.08, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 21, 'provider': 'KlingAI', 'model': 'Kling O1 Standard (December)', 'elo': 1198, 'price': 5.04, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 22, 'provider': 'PixVerse', 'model': 'PixVerse V5.5', 'elo': 1196, 'price': 6.40, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 23, 'provider': 'Luma Labs', 'model': 'Ray 3', 'elo': 1195, 'price': 13.20, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 24, 'provider': 'KlingAI', 'model': 'Kling 2.6 Pro (January)', 'elo': 1194, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 25, 'provider': 'KlingAI', 'model': 'Kling 2.6 Standard (January)', 'elo': 1188, 'price': 5.04, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 26, 'provider': 'KlingAI', 'model': 'Kling O1 Standard (January)', 'elo': 1188, 'price': 5.04, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 27, 'provider': 'Alibaba', 'model': 'Wan 2.6', 'elo': 1186, 'price': 9.00, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 28, 'provider': 'KlingAI', 'model': 'Kling 2.6 Pro (December)', 'elo': 1186, 'price': 4.20, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 29, 'provider': 'KlingAI', 'model': 'Kling O1 Pro (December)', 'elo': 1184, 'price': 10.08, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 30, 'provider': 'OpenAI', 'model': 'Sora 2 Pro', 'elo': 1184, 'price': 30.00, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 31, 'provider': 'Google', 'model': 'Veo 3 Fast Preview', 'elo': 1178, 'price': 9.00, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 32, 'provider': 'MiniMax', 'model': 'Hailuo 2.3', 'elo': 1176, 'price': 2.80, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 33, 'provider': 'MiniMax', 'model': 'Hailuo 02 Standard', 'elo': 1174, 'price': 2.80, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 34, 'provider': 'ByteDance Seed', 'model': 'Seedance 1.5 pro', 'elo': 1172, 'price': 5.93, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 35, 'provider': 'Vidu', 'model': 'Vidu Q2', 'elo': 1172, 'price': 6.10, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 36, 'provider': 'OpenAI', 'model': 'Sora 2 (December)', 'elo': 1170, 'price': 6.00, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 37, 'provider': 'PixVerse', 'model': 'PixVerse V5', 'elo': 1170, 'price': 6.40, 'released': 'Aug 2025', 'open_weight': False},
    {'rank': 38, 'provider': 'OpenAI', 'model': 'Sora 2 (October)', 'elo': 1161, 'price': 6.00, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 39, 'provider': 'Alibaba', 'model': 'Wan 2.5 Preview', 'elo': 1155, 'price': 9.00, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 40, 'provider': 'MiniMax', 'model': 'Hailuo 02 Pro', 'elo': 1152, 'price': 4.90, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 41, 'provider': 'ByteDance Seed', 'model': 'Seedance 1.0', 'elo': 1137, 'price': 7.32, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 42, 'provider': 'KlingAI', 'model': 'Kling 2.1 Master', 'elo': 1135, 'price': 16.80, 'released': 'May 2025', 'open_weight': False},
    {'rank': 43, 'provider': 'PixVerse', 'model': 'PixVerse V5.6 (January)', 'elo': 1133, 'price': 9.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 44, 'provider': 'Lightricks', 'model': 'Lightricks LTX-2', 'elo': 1127, 'price': 2.40, 'released': 'Oct 2025', 'open_weight': True},
    {'rank': 45, 'provider': 'Lightricks', 'model': 'Lightricks LTX-2 Pro', 'elo': 1126, 'price': 3.60, 'released': 'Oct 2025', 'open_weight': True},
    {'rank': 46, 'provider': 'Lightricks', 'model': 'Lightricks LTX-2.3', 'elo': 1124, 'price': 2.40, 'released': 'Mar 2026', 'open_weight': True},
    {'rank': 47, 'provider': 'Google', 'model': 'Veo 2', 'elo': 1121, 'price': 30.00, 'released': 'Dec 2024', 'open_weight': False},
    {'rank': 48, 'provider': 'Alibaba', 'model': 'Alibaba Wan', 'elo': 1107, 'price': 4.80, 'released': 'Jul 2025', 'open_weight': True},
    {'rank': 49, 'provider': 'Lightricks', 'model': 'Lightricks LTX-2.3 Pro', 'elo': 1106, 'price': 3.60, 'released': 'Mar 2026', 'open_weight': True},
    {'rank': 50, 'provider': 'KlingAI', 'model': 'Kling 2.0', 'elo': 1090, 'price': 16.80, 'released': 'Apr 2025', 'open_weight': False},
    {'rank': 51, 'provider': 'Pika Art', 'model': 'Pika 2.5', 'elo': 1083, 'price': None, 'released': 'Nov 2025', 'open_weight': False},
    {'rank': 52, 'provider': 'PixVerse', 'model': 'PixVerse V4.5', 'elo': 1079, 'price': 4.80, 'released': 'May 2025', 'open_weight': False},
    {'rank': 53, 'provider': 'ByteDance Seed', 'model': 'Seedance 1.0 Mini', 'elo': 1076, 'price': 2.22, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 54, 'provider': 'Pruna AI', 'model': 'P-Video', 'elo': 1063, 'price': 2.40, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 55, 'provider': 'Moonvalley', 'model': 'Marey', 'elo': 1052, 'price': 18.00, 'released': 'Jul 2025', 'open_weight': False},
    {'rank': 56, 'provider': 'OpenAI', 'model': 'Sora', 'elo': 1044, 'price': None, 'released': 'Dec 2024', 'open_weight': False},
    {'rank': 57, 'provider': 'KlingAI', 'model': 'Kling 1.5 Pro', 'elo': 1034, 'price': 6.00, 'released': 'Sept 2024', 'open_weight': False},
    {'rank': 58, 'provider': 'MiniMax', 'model': 'T2V-01-Director', 'elo': 1022, 'price': 4.30, 'released': 'Jan 2025', 'open_weight': False},
    {'rank': 59, 'provider': 'KlingAI', 'model': 'Kling 1.6 Standard', 'elo': 1022, 'price': 2.70, 'released': 'Dec 2024', 'open_weight': False},
    {'rank': 60, 'provider': 'KlingAI', 'model': 'Kling 1.6 Pro', 'elo': 1021, 'price': 5.88, 'released': 'Dec 2024', 'open_weight': False},
    {'rank': 61, 'provider': 'Pika Art', 'model': 'Pika 2.0', 'elo': 1020, 'price': None, 'released': 'Dec 2024', 'open_weight': False},
    {'rank': 62, 'provider': 'MiniMax', 'model': 'T2V-01', 'elo': 1019, 'price': 4.30, 'released': 'Sept 2024', 'open_weight': False},
    {'rank': 63, 'provider': 'Tencent', 'model': 'HunyuanVideo', 'elo': 1018, 'price': 4.50, 'released': 'Nov 2025', 'open_weight': False},
    {'rank': 64, 'provider': 'Alibaba', 'model': 'Alibaba Wan 2', 'elo': 1018, 'price': 4.80, 'released': 'Feb 2025', 'open_weight': False},
    {'rank': 65, 'provider': 'Leonardo.Ai', 'model': 'Motion 2.0', 'elo': 1012, 'price': 5.38, 'released': 'Jul 2025', 'open_weight': False},
    {'rank': 66, 'provider': 'Vidu', 'model': 'Vidu Q1', 'elo': 1008, 'price': 4.80, 'released': 'Apr 2025', 'open_weight': False},
    {'rank': 67, 'provider': 'Genmo', 'model': 'Genmo', 'elo': 1000, 'price': 4.80, 'released': 'Oct 2024', 'open_weight': False},
    {'rank': 68, 'provider': 'Tencent', 'model': 'Hunyuan Video', 'elo': 997, 'price': 4.80, 'released': 'Dec 2024', 'open_weight': False},
    {'rank': 69, 'provider': 'Runway', 'model': 'Runway Gen 3 Alpha', 'elo': 984, 'price': None, 'released': 'Jun 2024', 'open_weight': False},
    {'rank': 70, 'provider': 'Luma Labs', 'model': 'Ray 1', 'elo': 970, 'price': None, 'released': 'Jun 2024', 'open_weight': False},
    {'rank': 71, 'provider': 'Krea', 'model': 'Krea', 'elo': 963, 'price': 1.50, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 72, 'provider': 'Alibaba', 'model': 'Wan 2.2 5B', 'elo': 953, 'price': 1.80, 'released': 'Jul 2025', 'open_weight': True},
    {'rank': 73, 'provider': 'KlingAI', 'model': 'Kling 1.0', 'elo': 951, 'price': 2.70, 'released': 'Jun 2024', 'open_weight': False},
    {'rank': 74, 'provider': 'Luma Labs', 'model': 'Ray 2', 'elo': 951, 'price': 10.26, 'released': 'Feb 2025', 'open_weight': False},
    {'rank': 75, 'provider': 'Pika Art', 'model': 'Pika 2.2', 'elo': 946, 'price': None, 'released': 'Feb 2025', 'open_weight': False},
    {'rank': 76, 'provider': 'Haiper', 'model': 'Haiper 2.0', 'elo': 938, 'price': None, 'released': 'Oct 2024', 'open_weight': False},
    {'rank': 77, 'provider': 'Pika Art', 'model': 'Pika 1.5', 'elo': 936, 'price': None, 'released': 'Oct 2024', 'open_weight': False},
    {'rank': 78, 'provider': 'StepFun', 'model': 'Step-Video-T2V', 'elo': 917, 'price': 19.67, 'released': 'Feb 2025', 'open_weight': False},
    {'rank': 79, 'provider': 'Z AI', 'model': 'Z AI', 'elo': 805, 'price': 2.40, 'released': 'Aug 2024', 'open_weight': False},
    {'rank': 80, 'provider': 'Open Source', 'model': 'Open Source Models', 'elo': 769, 'price': 5.28, 'released': 'Oct 2024', 'open_weight': True},
]

T2V_WITH_AUDIO_DATA = [
    {'rank': 1, 'provider': 'Alibaba ATH', 'model': 'HappyHorse-1.0', 'elo': 1361, 'price': None, 'released': 'Apr 2026', 'open_weight': False},
    {'rank': 2, 'provider': 'ByteDance Seed', 'model': 'Dreamina Seedance 2.0 720p', 'elo': 1268, 'price': None, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 3, 'provider': 'KlingAI', 'model': 'Kling 3.0 1080p (Pro)', 'elo': 1247, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 4, 'provider': 'Skywork AI', 'model': 'SkyReels V4', 'elo': 1234, 'price': 7.20, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 5, 'provider': 'xAI', 'model': 'grok-imagine-video', 'elo': 1232, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 6, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 1080p (Pro)', 'elo': 1230, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 7, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 720p (Standard)', 'elo': 1223, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 8, 'provider': 'Google', 'model': 'Veo 3.1 Preview', 'elo': 1222, 'price': 12.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 9, 'provider': 'Vidu', 'model': 'Vidu Q3 Pro', 'elo': 1221, 'price': 9.60, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 10, 'provider': 'Google', 'model': 'Veo 3', 'elo': 1217, 'price': 12.00, 'released': 'Jul 2025', 'open_weight': False},
    {'rank': 11, 'provider': 'PixVerse', 'model': 'PixVerse V5.6', 'elo': 1217, 'price': 9.00, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 12, 'provider': 'Google', 'model': 'Veo 3 Preview', 'elo': 1217, 'price': 30.00, 'released': 'May 2025', 'open_weight': False},
    {'rank': 13, 'provider': 'Runway', 'model': 'Runway Gen-4.5', 'elo': 1216, 'price': None, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 14, 'provider': 'Google', 'model': 'Veo 3.1 Fast Preview', 'elo': 1216, 'price': 6.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 15, 'provider': 'PixVerse', 'model': 'PixVerse V6', 'elo': 1212, 'price': 5.40, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 16, 'provider': 'KlingAI', 'model': 'Kling 3.0 720p (Standard)', 'elo': 1212, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 17, 'provider': 'Google', 'model': 'Veo 3.1', 'elo': 1208, 'price': 12.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 18, 'provider': 'KlingAI', 'model': 'Kling 2.5 Turbo 1080p', 'elo': 1207, 'price': 4.20, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 19, 'provider': 'Google', 'model': 'Veo 3.1 Fast', 'elo': 1205, 'price': 6.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 20, 'provider': 'KlingAI', 'model': 'Kling O1 Pro (January)', 'elo': 1203, 'price': 10.08, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 21, 'provider': 'KlingAI', 'model': 'Kling O1 Standard (December)', 'elo': 1198, 'price': 5.04, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 22, 'provider': 'PixVerse', 'model': 'PixVerse V5.5', 'elo': 1196, 'price': 6.40, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 23, 'provider': 'Luma Labs', 'model': 'Ray 3', 'elo': 1195, 'price': 13.20, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 24, 'provider': 'KlingAI', 'model': 'Kling 2.6 Pro (January)', 'elo': 1194, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 25, 'provider': 'KlingAI', 'model': 'Kling 2.6 Standard (January)', 'elo': 1188, 'price': 5.04, 'released': 'Jan 2026', 'open_weight': False},
]

I2V_NO_AUDIO_DATA = [
    {'rank': 1, 'provider': 'Alibaba ATH', 'model': 'HappyHorse-1.0', 'elo': 1398, 'price': None, 'released': 'Apr 2026', 'open_weight': False},
    {'rank': 2, 'provider': 'ByteDance Seed', 'model': 'Dreamina Seedance 2.0 720p', 'elo': 1347, 'price': None, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 3, 'provider': 'xAI', 'model': 'grok-imagine-video', 'elo': 1326, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 4, 'provider': 'PixVerse', 'model': 'PixVerse V6', 'elo': 1314, 'price': 5.40, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 5, 'provider': 'Baidu', 'model': 'GenFlare 2.0', 'elo': 1309, 'price': None, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 6, 'provider': 'Skywork AI', 'model': 'SkyReels V4', 'elo': 1286, 'price': 7.20, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 7, 'provider': 'KlingAI', 'model': 'Kling 2.5 Turbo 1080p', 'elo': 1286, 'price': 4.20, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 8, 'provider': 'Vidu', 'model': 'Vidu Q3 Pro', 'elo': 1285, 'price': 9.60, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 9, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 1080p (Pro)', 'elo': 1284, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 10, 'provider': 'KlingAI', 'model': 'Kling 3.0 1080p (Pro)', 'elo': 1282, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 11, 'provider': 'PixVerse', 'model': 'PixVerse V5.6', 'elo': 1280, 'price': 9.00, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 12, 'provider': 'MiniMax', 'model': 'Hailuo 02 0616', 'elo': 1277, 'price': 4.90, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 13, 'provider': 'Google', 'model': 'Veo 3.1 Fast Preview', 'elo': 1277, 'price': 6.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 14, 'provider': 'Google', 'model': 'Veo 3.1 Preview', 'elo': 1276, 'price': 12.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 15, 'provider': 'Google', 'model': 'Veo 3.1 Fast', 'elo': 1272, 'price': 6.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 16, 'provider': 'KlingAI', 'model': 'Kling 2.6 Standard (January)', 'elo': 1268, 'price': None, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 17, 'provider': 'PixVerse', 'model': 'PixVerse V5.5', 'elo': 1266, 'price': 6.40, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 18, 'provider': 'KlingAI', 'model': 'Kling 3.0 720p (Standard)', 'elo': 1266, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 19, 'provider': 'Runway', 'model': 'Runway Gen-4.5', 'elo': 1264, 'price': None, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 20, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 720p (Standard)', 'elo': 1263, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 21, 'provider': 'Baidu', 'model': 'GenFlare', 'elo': 1262, 'price': None, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 22, 'provider': 'Video Rebirth', 'model': 'Avenger 0.5 Pro', 'elo': 1262, 'price': None, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 23, 'provider': 'PixVerse', 'model': 'PixVerse V5', 'elo': 1259, 'price': 6.40, 'released': 'Aug 2025', 'open_weight': False},
    {'rank': 24, 'provider': 'TeleAI', 'model': 'TeleVideo 2.0', 'elo': 1254, 'price': None, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 25, 'provider': 'KlingAI', 'model': 'Kling 2.6 Pro (January)', 'elo': 1252, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 26, 'provider': 'ByteDance Seed', 'model': 'Seedance 1.5 pro', 'elo': 1250, 'price': 5.93, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 27, 'provider': 'Google', 'model': 'Veo 3.1', 'elo': 1245, 'price': 12.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 28, 'provider': 'KlingAI', 'model': 'Kling 2.6 Pro (December)', 'elo': 1245, 'price': 4.20, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 29, 'provider': 'PixVerse', 'model': 'PixVerse V5.6 (January)', 'elo': 1244, 'price': 9.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 30, 'provider': 'MiniMax', 'model': 'Hailuo 02 Pro', 'elo': 1242, 'price': 4.90, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 31, 'provider': 'Alibaba', 'model': 'Wan 2.5 Preview', 'elo': 1242, 'price': 9.00, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 32, 'provider': 'MiniMax', 'model': 'Hailuo 2.3', 'elo': 1240, 'price': 2.80, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 33, 'provider': 'MiniMax', 'model': 'Hailuo 2.3 Fast', 'elo': 1237, 'price': 1.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 34, 'provider': 'ByteDance Seed', 'model': 'Seedance 1.0', 'elo': 1237, 'price': 7.32, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 35, 'provider': 'MiniMax', 'model': 'Hailuo 02 Standard', 'elo': 1236, 'price': 2.80, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 36, 'provider': 'Video Rebirth', 'model': 'Avenger 0.5', 'elo': 1232, 'price': None, 'released': 'Jul 2025', 'open_weight': False},
    {'rank': 37, 'provider': 'Google', 'model': 'Veo 3 Preview', 'elo': 1232, 'price': 30.00, 'released': 'May 2025', 'open_weight': False},
    {'rank': 38, 'provider': 'Vidu', 'model': 'Vidu Q2 Turbo', 'elo': 1230, 'price': 4.00, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 39, 'provider': 'Vidu', 'model': 'Vidu Q2 Pro', 'elo': 1229, 'price': 6.10, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 40, 'provider': 'Google', 'model': 'Veo 3', 'elo': 1223, 'price': 12.00, 'released': 'Jul 2025', 'open_weight': False},
    {'rank': 41, 'provider': 'Luma Labs', 'model': 'Ray 3', 'elo': 1223, 'price': 13.20, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 42, 'provider': 'Alibaba', 'model': 'Wan 2.6', 'elo': 1207, 'price': 9.00, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 43, 'provider': 'KlingAI', 'model': 'Kling 2.1 Master', 'elo': 1204, 'price': 16.80, 'released': 'May 2025', 'open_weight': False},
    {'rank': 44, 'provider': 'Pika Art', 'model': 'Pika 2.5', 'elo': 1200, 'price': None, 'released': 'Nov 2025', 'open_weight': False},
    {'rank': 45, 'provider': 'MiniMax', 'model': 'Hailuo 02 Fast', 'elo': 1196, 'price': 1.00, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 46, 'provider': 'Lightricks', 'model': 'LTX-2 Pro', 'elo': 1191, 'price': 3.60, 'released': 'Oct 2025', 'open_weight': True},
    {'rank': 47, 'provider': 'KlingAI', 'model': 'Kling 2.1 Pro', 'elo': 1189, 'price': 5.88, 'released': 'May 2025', 'open_weight': False},
    {'rank': 48, 'provider': 'Lightricks', 'model': 'LTX-2 Fast', 'elo': 1176, 'price': 2.40, 'released': 'Oct 2025', 'open_weight': True},
    {'rank': 49, 'provider': 'KlingAI', 'model': 'Kling 2.1 Standard', 'elo': 1172, 'price': 3.36, 'released': 'May 2025', 'open_weight': False},
    {'rank': 50, 'provider': 'KlingAI', 'model': 'Kling 2.0', 'elo': 1171, 'price': 16.80, 'released': 'Apr 2025', 'open_weight': False},
    {'rank': 51, 'provider': 'Lightricks', 'model': 'LTX-2.3 Fast', 'elo': 1162, 'price': 2.40, 'released': 'Mar 2026', 'open_weight': True},
    {'rank': 52, 'provider': 'Midjourney', 'model': 'Midjourney V1', 'elo': 1161, 'price': None, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 53, 'provider': 'Lightricks', 'model': 'LTX-2.3 Pro', 'elo': 1155, 'price': 3.60, 'released': 'Mar 2026', 'open_weight': True},
    {'rank': 54, 'provider': 'HiDream', 'model': 'Vivago 2.0', 'elo': 1152, 'price': None, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 55, 'provider': 'PixVerse', 'model': 'PixVerse V4.5', 'elo': 1134, 'price': 4.80, 'released': 'May 2025', 'open_weight': False},
    {'rank': 56, 'provider': 'ByteDance Seed', 'model': 'Seedance 1.0 Mini', 'elo': 1132, 'price': None, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 57, 'provider': 'KlingAI', 'model': 'Kling 1.6 Pro', 'elo': 1129, 'price': 5.88, 'released': 'Dec 2024', 'open_weight': False},
    {'rank': 58, 'provider': 'Pruna AI', 'model': 'P-Video', 'elo': 1127, 'price': 1.20, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 59, 'provider': 'Tencent', 'model': 'HunyuanVideo-1.5 (Fal)', 'elo': 1117, 'price': 4.50, 'released': 'Nov 2025', 'open_weight': True},
    {'rank': 60, 'provider': 'Alibaba', 'model': 'Wan 2.2 A14B', 'elo': 1112, 'price': 4.80, 'released': 'Jul 2025', 'open_weight': True},
    {'rank': 61, 'provider': 'Runway', 'model': 'Runway Gen 4', 'elo': 1093, 'price': None, 'released': 'Mar 2025', 'open_weight': False},
    {'rank': 62, 'provider': 'Google', 'model': 'Veo 2', 'elo': 1092, 'price': 30.00, 'released': 'Dec 2024', 'open_weight': False},
    {'rank': 63, 'provider': 'MiniMax', 'model': 'I2V-01-Director', 'elo': 1041, 'price': 4.30, 'released': 'Feb 2025', 'open_weight': False},
    {'rank': 64, 'provider': 'Lightricks', 'model': 'LTX Video v0.9.7 13B', 'elo': 1037, 'price': 1.20, 'released': 'May 2025', 'open_weight': True},
    {'rank': 65, 'provider': 'Vidu', 'model': 'Vidu Q1', 'elo': 1026, 'price': 4.80, 'released': 'Apr 2025', 'open_weight': False},
    {'rank': 66, 'provider': 'Leonardo.Ai', 'model': 'Motion 2.0', 'elo': 1024, 'price': 5.38, 'released': 'Jul 2025', 'open_weight': False},
    {'rank': 67, 'provider': 'Moonvalley', 'model': 'Marey', 'elo': 1010, 'price': 18.00, 'released': 'Jul 2025', 'open_weight': False},
    {'rank': 68, 'provider': 'Pika Art', 'model': 'Pika 2.2', 'elo': 1004, 'price': None, 'released': 'Feb 2025', 'open_weight': False},
    {'rank': 69, 'provider': 'Runway', 'model': 'Runway Gen 3 Alpha Turbo', 'elo': 1001, 'price': None, 'released': 'Aug 2024', 'open_weight': False},
    {'rank': 70, 'provider': 'Alibaba', 'model': 'Wan 2.1 14B', 'elo': 1000, 'price': 4.80, 'released': 'Feb 2025', 'open_weight': True},
    {'rank': 71, 'provider': 'Runway', 'model': 'Runway Gen 3 Alpha', 'elo': 995, 'price': None, 'released': 'Jun 2024', 'open_weight': False},
    {'rank': 72, 'provider': 'Alibaba', 'model': 'Wan 2.2 5B', 'elo': 987, 'price': 1.80, 'released': 'Jul 2025', 'open_weight': True},
    {'rank': 73, 'provider': 'OpenAI', 'model': 'Sora', 'elo': 980, 'price': None, 'released': 'Dec 2024', 'open_weight': False},
    {'rank': 74, 'provider': 'Tencent', 'model': 'Hunyuan Video (Fal)', 'elo': 921, 'price': 4.80, 'released': 'Dec 2024', 'open_weight': False},
]

I2V_WITH_AUDIO_DATA = [
    {'rank': 1, 'provider': 'Alibaba ATH', 'model': 'HappyHorse-1.0', 'elo': 1398, 'price': None, 'released': 'Apr 2026', 'open_weight': False},
    {'rank': 2, 'provider': 'ByteDance Seed', 'model': 'Dreamina Seedance 2.0 720p', 'elo': 1347, 'price': None, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 3, 'provider': 'xAI', 'model': 'grok-imagine-video', 'elo': 1326, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 4, 'provider': 'PixVerse', 'model': 'PixVerse V6', 'elo': 1314, 'price': 5.40, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 5, 'provider': 'Skywork AI', 'model': 'SkyReels V4', 'elo': 1286, 'price': 7.20, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 6, 'provider': 'KlingAI', 'model': 'Kling 2.5 Turbo 1080p', 'elo': 1286, 'price': 4.20, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 7, 'provider': 'Vidu', 'model': 'Vidu Q3 Pro', 'elo': 1285, 'price': 9.60, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 8, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 1080p (Pro)', 'elo': 1284, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 9, 'provider': 'KlingAI', 'model': 'Kling 3.0 1080p (Pro)', 'elo': 1282, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 10, 'provider': 'PixVerse', 'model': 'PixVerse V5.6', 'elo': 1280, 'price': 9.00, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 11, 'provider': 'MiniMax', 'model': 'Hailuo 02 0616', 'elo': 1277, 'price': 4.90, 'released': 'Jun 2025', 'open_weight': False},
    {'rank': 12, 'provider': 'Google', 'model': 'Veo 3.1 Fast Preview', 'elo': 1277, 'price': 6.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 13, 'provider': 'Google', 'model': 'Veo 3.1 Preview', 'elo': 1276, 'price': 12.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 14, 'provider': 'Google', 'model': 'Veo 3.1 Fast', 'elo': 1272, 'price': 6.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 15, 'provider': 'KlingAI', 'model': 'Kling 2.6 Standard (January)', 'elo': 1268, 'price': None, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 16, 'provider': 'PixVerse', 'model': 'PixVerse V5.5', 'elo': 1266, 'price': 6.40, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 17, 'provider': 'KlingAI', 'model': 'Kling 3.0 720p (Standard)', 'elo': 1266, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 18, 'provider': 'Runway', 'model': 'Runway Gen-4.5', 'elo': 1264, 'price': None, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 19, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 720p (Standard)', 'elo': 1263, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 20, 'provider': 'PixVerse', 'model': 'PixVerse V5', 'elo': 1259, 'price': 6.40, 'released': 'Aug 2025', 'open_weight': False},
    {'rank': 21, 'provider': 'KlingAI', 'model': 'Kling 2.6 Pro (January)', 'elo': 1252, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 22, 'provider': 'ByteDance Seed', 'model': 'Seedance 1.5 pro', 'elo': 1250, 'price': 5.93, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 23, 'provider': 'Google', 'model': 'Veo 3.1', 'elo': 1245, 'price': 12.00, 'released': 'Jan 2026', 'open_weight': False},
]

def get_or_create_provider(provider_name: str) -> Provider:
    provider = Provider.query.filter_by(display_name=provider_name).first()
    if not provider:
        provider = Provider.query.filter_by(name=provider_name.lower().replace(' ', '_').replace('-', '_')).first()
    if not provider:
        provider = Provider(
            name=provider_name.lower().replace(' ', '_').replace('-', '_'),
            display_name=provider_name
        )
        db.session.add(provider)
        db.session.commit()
    return provider

def get_or_create_model(model_data: dict, provider: Provider) -> Model:
    model_name = model_data['model'].lower().replace(' ', '_').replace('-', '_').replace('(', '').replace(')', '').replace('.', '_')
    model = Model.query.filter_by(display_name=model_data['model']).first()
    if not model:
        model = Model(
            provider_id=provider.id,
            name=model_name,
            display_name=model_data['model'],
            model_type='t2v' if 't2v' in str(model_data) else 'i2v',
            is_open_weight=model_data.get('open_weight', False),
            supports_audio=False
        )
        db.session.add(model)
        db.session.commit()
    return model

def import_leaderboard_data(data_list: list, category: str, with_audio: bool):
    print(f"  - 导入 {category} {'带音频' if with_audio else '无音频'} 数据...")
    count = 0
    
    for item in data_list:
        provider = get_or_create_provider(item['provider'])
        model = get_or_create_model(item, provider)
        
        existing = LeaderboardEntry.query.filter_by(
            model_id=model.id,
            category=category,
            with_audio=with_audio
        ).first()
        
        if not existing:
            entry = LeaderboardEntry(
                model_id=model.id,
                category=category,
                with_audio=with_audio,
                elo_score=item.get('elo'),
                elo_rank=item.get('rank'),
                price_per_minute=item.get('price'),
                sample_config={'released': item.get('released')}
            )
            db.session.add(entry)
            count += 1
    
    db.session.commit()
    print(f"    添加了 {count} 条新记录")
    return count

def verify_counts():
    print("\n验证数据数量...")
    
    actual_counts = {
        't2v_no_audio': LeaderboardEntry.query.filter_by(category='t2v', with_audio=False).count(),
        't2v_with_audio': LeaderboardEntry.query.filter_by(category='t2v', with_audio=True).count(),
        'i2v_no_audio': LeaderboardEntry.query.filter_by(category='i2v', with_audio=False).count(),
        'i2v_with_audio': LeaderboardEntry.query.filter_by(category='i2v', with_audio=True).count(),
    }
    
    all_match = True
    for key, expected in EXPECTED_COUNTS.items():
        actual = actual_counts[key]
        status = '✓' if actual == expected else '✗'
        print(f"  {status} {key}: 预期 {expected}, 实际 {actual}")
        if actual != expected:
            all_match = False
    
    return all_match, actual_counts

def import_all_data(clear_first: bool = False):
    app = create_app('development')
    
    with app.app_context():
        db.create_all()
        
        if clear_first:
            print("清除现有数据...")
            LeaderboardEntry.query.delete()
            Model.query.delete()
            Provider.query.delete()
            db.session.commit()
        
        print("开始导入数据...\n")
        
        print("1. 导入 Text to Video (无音频) - 预期 80 条")
        import_leaderboard_data(T2V_NO_AUDIO_DATA, 't2v', False)
        
        print("\n2. 导入 Text to Video (带音频) - 预期 25 条")
        import_leaderboard_data(T2V_WITH_AUDIO_DATA, 't2v', True)
        
        print("\n3. 导入 Image to Video (无音频) - 预期 74 条")
        import_leaderboard_data(I2V_NO_AUDIO_DATA, 'i2v', False)
        
        print("\n4. 导入 Image to Video (带音频) - 预期 23 条")
        import_leaderboard_data(I2V_WITH_AUDIO_DATA, 'i2v', True)
        
        all_match, counts = verify_counts()
        
        print(f"\n{'='*50}")
        if all_match:
            print("✓ 所有数据数量验证通过！")
        else:
            print("✗ 数据数量不匹配！")
        
        print(f"\n统计摘要:")
        print(f"  提供商总数: {Provider.query.count()}")
        print(f"  模型总数: {Model.query.count()}")
        print(f"  T2V 无音频: {counts['t2v_no_audio']}")
        print(f"  T2V 带音频: {counts['t2v_with_audio']}")
        print(f"  I2V 无音频: {counts['i2v_no_audio']}")
        print(f"  I2V 带音频: {counts['i2v_with_audio']}")
        
        return all_match

if __name__ == '__main__':
    clear_first = len(sys.argv) > 1 and sys.argv[1] == '--clear'
    success = import_all_data(clear_first=clear_first)
    sys.exit(0 if success else 1)