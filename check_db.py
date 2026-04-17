import sys
sys.path.insert(0, '.')

from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry

app = create_app('development')

with app.app_context():
    print("=" * 60)
    print("Analyzing Database Issues")
    print("=" * 60)
    
    # Check for duplicate models
    print("\n1. Checking for duplicate models...")
    models = Model.query.all()
    model_names = {}
    for m in models:
        if m.display_name in model_names:
            model_names[m.display_name].append(m)
        else:
            model_names[m.display_name] = [m]
    
    duplicates = {k: v for k, v in model_names.items() if len(v) > 1}
    if duplicates:
        print(f"   Found {len(duplicates)} duplicate models:")
        for name, models_list in duplicates.items():
            print(f"   - {name}: {len(models_list)} entries")
    else:
        print("   No duplicate models found.")
    
    # Check for duplicate leaderboard entries
    print("\n2. Checking for duplicate leaderboard entries...")
    entries = LeaderboardEntry.query.all()
    entry_keys = {}
    for e in entries:
        key = (e.model_id, e.category, e.with_audio)
        if key in entry_keys:
            entry_keys[key].append(e)
        else:
            entry_keys[key] = [e]
    
    duplicate_entries = {k: v for k, v in entry_keys.items() if len(v) > 1}
    if duplicate_entries:
        print(f"   Found {len(duplicate_entries)} duplicate leaderboard entries!")
        
        # Show some examples
        for key, entries_list in list(duplicate_entries.items())[:5]:
            model = Model.query.get(key[0])
            print(f"   - Model: {model.display_name if model else 'Unknown'}, category: {key[1]}, with_audio: {key[2]}: {len(entries_list)} entries")
    else:
        print("   No duplicate leaderboard entries found.")
    
    # Check I2V No Audio entries
    print("\n3. I2V (No Audio) entries:")
    i2v_no_audio = LeaderboardEntry.query.filter_by(category='i2v', with_audio=False).order_by(LeaderboardEntry.elo_rank.asc()).all()
    print(f"   Total: {len(i2v_no_audio)}")
    for e in i2v_no_audio[:10]:
        model = Model.query.get(e.model_id)
        print(f"   Rank {e.elo_rank}: {model.display_name if model else 'Unknown'} (ELO: {e.elo_score})")
    
    # Check I2V With Audio entries
    print("\n4. I2V (With Audio) entries:")
    i2v_with_audio = LeaderboardEntry.query.filter_by(category='i2v', with_audio=True).order_by(LeaderboardEntry.elo_rank.asc()).all()
    print(f"   Total: {len(i2v_with_audio)}")
    for e in i2v_with_audio[:10]:
        model = Model.query.get(e.model_id)
        print(f"   Rank {e.elo_rank}: {model.display_name if model else 'Unknown'} (ELO: {e.elo_score})")
    
    print("\nDone!")
