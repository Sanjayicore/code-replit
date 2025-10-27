from flask import Flask, render_template, send_from_directory
from flask_login import LoginManager
from flask_cors import CORS
from backend.models import db, User
from backend.routes import api
from backend.seed_data import seed_database
import os

app = Flask(__name__, template_folder='templates', static_folder='frontend/static')
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///fantasy_sports.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

CORS(app)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'index'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.register_blueprint(api, url_prefix='/api')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/matches')
def matches():
    return render_template('matches.html')

@app.route('/create-team/<int:match_id>')
def create_team(match_id):
    return render_template('create_team.html', match_id=match_id)

@app.route('/my-teams')
def my_teams():
    return render_template('my_teams.html')

@app.route('/contests/<int:match_id>')
def contests(match_id):
    return render_template('contests.html', match_id=match_id)

@app.route('/leaderboard/<int:contest_id>')
def leaderboard(contest_id):
    return render_template('leaderboard.html', contest_id=contest_id)

if __name__ == '__main__':
    with app.app_context():
        if not os.path.exists('fantasy_sports.db'):
            seed_database()
            print("Database created and seeded!")
        else:
            print("Using existing database")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
