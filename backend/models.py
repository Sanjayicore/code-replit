from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    wallet_balance = db.Column(db.Float, default=1000.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user_teams = db.relationship('UserTeam', backref='user', lazy=True, cascade='all, delete-orphan')
    contest_entries = db.relationship('ContestEntry', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Match(db.Model):
    __tablename__ = 'matches'
    id = db.Column(db.Integer, primary_key=True)
    team_a = db.Column(db.String(100), nullable=False)
    team_b = db.Column(db.String(100), nullable=False)
    match_date = db.Column(db.DateTime, nullable=False)
    venue = db.Column(db.String(200))
    status = db.Column(db.String(50), default='upcoming')
    
    players = db.relationship('Player', backref='match', lazy=True, cascade='all, delete-orphan')
    contests = db.relationship('Contest', backref='match', lazy=True, cascade='all, delete-orphan')

class Player(db.Model):
    __tablename__ = 'players'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    team = db.Column(db.String(50), nullable=False)
    role = db.Column(db.String(50), nullable=False)
    credits = db.Column(db.Float, nullable=False)
    points = db.Column(db.Integer, default=0)
    match_id = db.Column(db.Integer, db.ForeignKey('matches.id'), nullable=False)

class UserTeam(db.Model):
    __tablename__ = 'user_teams'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    match_id = db.Column(db.Integer, db.ForeignKey('matches.id'), nullable=False)
    captain_id = db.Column(db.Integer, db.ForeignKey('players.id'))
    vice_captain_id = db.Column(db.Integer, db.ForeignKey('players.id'))
    total_credits = db.Column(db.Float, default=0)
    total_points = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    players = db.relationship('Player', secondary='team_players', backref='user_teams')
    match = db.relationship('Match', backref='user_teams')
    captain = db.relationship('Player', foreign_keys=[captain_id])
    vice_captain = db.relationship('Player', foreign_keys=[vice_captain_id])

class TeamPlayer(db.Model):
    __tablename__ = 'team_players'
    id = db.Column(db.Integer, primary_key=True)
    user_team_id = db.Column(db.Integer, db.ForeignKey('user_teams.id'), nullable=False)
    player_id = db.Column(db.Integer, db.ForeignKey('players.id'), nullable=False)

class Contest(db.Model):
    __tablename__ = 'contests'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    match_id = db.Column(db.Integer, db.ForeignKey('matches.id'), nullable=False)
    entry_fee = db.Column(db.Float, nullable=False)
    prize_pool = db.Column(db.Float, nullable=False)
    max_entries = db.Column(db.Integer, nullable=False)
    current_entries = db.Column(db.Integer, default=0)
    status = db.Column(db.String(50), default='open')
    
    entries = db.relationship('ContestEntry', backref='contest', lazy=True, cascade='all, delete-orphan')

class ContestEntry(db.Model):
    __tablename__ = 'contest_entries'
    id = db.Column(db.Integer, primary_key=True)
    contest_id = db.Column(db.Integer, db.ForeignKey('contests.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    user_team_id = db.Column(db.Integer, db.ForeignKey('user_teams.id'), nullable=False)
    rank = db.Column(db.Integer)
    winnings = db.Column(db.Float, default=0)
    joined_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user_team = db.relationship('UserTeam', backref='contest_entries')
