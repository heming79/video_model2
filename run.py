from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry

app = create_app('development')

@app.shell_context_processor
def make_shell_context():
    return {
        'db': db,
        'Provider': Provider,
        'Model': Model,
        'LeaderboardEntry': LeaderboardEntry
    }

if __name__ == '__main__':
    import os
    
    debug_mode = os.getenv('FLASK_DEBUG', 'false').lower() == 'true'
    use_reloader = debug_mode
    
    app.run(host='0.0.0.0', port=5000, debug=debug_mode, use_reloader=use_reloader)
