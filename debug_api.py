import sys
sys.path.insert(0, '.')

from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry

app = create_app('development')

with app.app_context():
    print("=" * 60)
    print("Testing LeaderboardEntry queries...")
    print("=" * 60)
    
    print("\n1. All entries:")
    entries = LeaderboardEntry.query.all()
    print(f"   Total: {len(entries)}")
    
    print("\n2. T2V entries:")
    t2v_entries = LeaderboardEntry.query.filter_by(category='t2v').all()
    print(f"   Total: {len(t2v_entries)}")
    
    print("\n3. T2V with_audio=False:")
    t2v_no_audio = LeaderboardEntry.query.filter_by(category='t2v', with_audio=False).all()
    print(f"   Total: {len(t2v_no_audio)}")
    for e in t2v_no_audio[:3]:
        print(f"   - {e.model.display_name if e.model else 'No model'}: elo={e.elo_score}")
    
    print("\n4. T2V with_audio=True:")
    t2v_with_audio = LeaderboardEntry.query.filter_by(category='t2v', with_audio=True).all()
    print(f"   Total: {len(t2v_with_audio)}")
    for e in t2v_with_audio[:3]:
        print(f"   - {e.model.display_name if e.model else 'No model'}: elo={e.elo_score}")
    
    print("\n5. I2V entries:")
    i2v_entries = LeaderboardEntry.query.filter_by(category='i2v').all()
    print(f"   Total: {len(i2v_entries)}")
    
    print("\n6. Testing to_dict():")
    try:
        if t2v_no_audio:
            entry = t2v_no_audio[0]
            print(f"   Entry: {entry.model.display_name if entry.model else 'N/A'}")
            data = entry.to_dict()
            print(f"   to_dict() keys: {list(data.keys())}")
            print(f"   display_name: {data.get('display_name')}")
            print(f"   elo_score: {data.get('elo_score')}")
            print(f"   price_per_minute: {data.get('price_per_minute')}")
            print(f"   generation_time: {data.get('generation_time')}")
    except Exception as e:
        print(f"   Error: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "=" * 60)
    print("Done!")
