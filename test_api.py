import urllib.request
import json

BASE_URL = 'http://127.0.0.1:5000'

def test_api(endpoint):
    try:
        url = f"{BASE_URL}{endpoint}"
        print(f"Testing: {url}")
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=5) as response:
            data = response.read().decode('utf-8')
            print(f"Status: {response.status}")
            try:
                json_data = json.loads(data)
                print(f"Response (JSON): {json.dumps(json_data, indent=2, ensure_ascii=False)[:500]}...")
                return json_data
            except json.JSONDecodeError:
                print(f"Response (not JSON): {data[:500]}...")
                return data
    except Exception as e:
        print(f"Error: {e}")
        return None

print("=" * 60)
print("Testing API endpoints...")
print("=" * 60)

print("\n1. Testing /api/stats")
stats = test_api('/api/stats')

print("\n2. Testing /api/leaderboard/t2v?with_audio=false")
t2v_no_audio = test_api('/api/leaderboard/t2v?with_audio=false')

print("\n3. Testing /api/leaderboard/t2v?with_audio=true")
t2v_with_audio = test_api('/api/leaderboard/t2v?with_audio=true')

print("\n4. Testing /api/leaderboard/i2v?with_audio=false")
i2v_no_audio = test_api('/api/leaderboard/i2v?with_audio=false')

print("\n5. Testing /api/leaderboard/i2v?with_audio=true")
i2v_with_audio = test_api('/api/leaderboard/i2v?with_audio=true')

print("\n" + "=" * 60)
print("Summary:")
print("=" * 60)
if stats:
    print(f"- Stats: {stats}")
if isinstance(t2v_no_audio, list):
    print(f"- T2V (no audio): {len(t2v_no_audio)} entries")
if isinstance(t2v_with_audio, list):
    print(f"- T2V (with audio): {len(t2v_with_audio)} entries")
if isinstance(i2v_no_audio, list):
    print(f"- I2V (no audio): {len(i2v_no_audio)} entries")
if isinstance(i2v_with_audio, list):
    print(f"- I2V (with audio): {len(i2v_with_audio)} entries")
