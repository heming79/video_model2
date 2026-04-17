import urllib.request
import json

BASE_URL = 'http://127.0.0.1:5000'

def test_api(endpoint):
    try:
        url = f"{BASE_URL}{endpoint}"
        print(f"\nTesting: {url}")
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=5) as response:
            data = response.read().decode('utf-8')
            try:
                json_data = json.loads(data)
                return json_data
            except json.JSONDecodeError:
                print(f"Response (not JSON): {data[:500]}")
                return None
    except Exception as e:
        print(f"Error: {e}")
        return None

print("=" * 60)
print("API Test for I2V Leaderboard")
print("=" * 60)

# Test I2V No Audio
print("\n1. I2V (No Audio) Leaderboard:")
i2v_data = test_api('/api/leaderboard/i2v?with_audio=false')
if i2v_data and isinstance(i2v_data, list):
    print(f"   Total entries: {len(i2v_data)}")
    # Sort by elo_rank
    sorted_data = sorted(i2v_data, key=lambda x: x.get('elo_rank', 999) if x.get('elo_rank') is not None else 999)
    for i, m in enumerate(sorted_data[:5], 1):
        print(f"   {i}. {m.get('display_name', m.get('name'))}: ELO={m.get('elo_score')}, rank={m.get('elo_rank')}")

# Test I2V With Audio
print("\n2. I2V (With Audio) Leaderboard:")
i2v_audio_data = test_api('/api/leaderboard/i2v?with_audio=true')
if i2v_audio_data and isinstance(i2v_audio_data, list):
    print(f"   Total entries: {len(i2v_audio_data)}")
    sorted_data = sorted(i2v_audio_data, key=lambda x: x.get('elo_rank', 999) if x.get('elo_rank') is not None else 999)
    for i, m in enumerate(sorted_data[:5], 1):
        print(f"   {i}. {m.get('display_name', m.get('name'))}: ELO={m.get('elo_score')}, rank={m.get('elo_rank')}")
