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
    app.run(host='0.0.0.0', port=5000, debug=True)
