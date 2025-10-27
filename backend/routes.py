from flask import Blueprint, request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from backend.models import db, User, Match, Player, UserTeam, Contest, ContestEntry, TeamPlayer
from datetime import datetime

api = Blueprint('api', __name__)

@api.route('/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already exists'}), 400
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already exists'}), 400
    
    user = User(
        username=data['username'],
        email=data['email']
    )
    user.set_password(data['password'])
    
    db.session.add(user)
    db.session.commit()
    
    login_user(user)
    
    return jsonify({
        'message': 'User registered successfully',
        'user': {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'wallet_balance': user.wallet_balance
        }
    }), 201

@api.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({'error': 'Invalid username or password'}), 401
    
    login_user(user)
    
    return jsonify({
        'message': 'Login successful',
        'user': {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'wallet_balance': user.wallet_balance
        }
    }), 200

@api.route('/auth/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify({'message': 'Logout successful'}), 200

@api.route('/auth/user', methods=['GET'])
@login_required
def get_current_user():
    return jsonify({
        'id': current_user.id,
        'username': current_user.username,
        'email': current_user.email,
        'wallet_balance': current_user.wallet_balance
    }), 200

@api.route('/matches', methods=['GET'])
def get_matches():
    matches = Match.query.all()
    return jsonify([{
        'id': match.id,
        'team_a': match.team_a,
        'team_b': match.team_b,
        'match_date': match.match_date.isoformat(),
        'venue': match.venue,
        'status': match.status
    } for match in matches]), 200

@api.route('/matches/<int:match_id>/players', methods=['GET'])
def get_match_players(match_id):
    players = Player.query.filter_by(match_id=match_id).all()
    return jsonify([{
        'id': player.id,
        'name': player.name,
        'team': player.team,
        'role': player.role,
        'credits': player.credits,
        'points': player.points
    } for player in players]), 200

@api.route('/teams/create', methods=['POST'])
@login_required
def create_team():
    data = request.get_json()
    
    team = UserTeam(
        name=data['name'],
        user_id=current_user.id,
        match_id=data['match_id'],
        captain_id=data['captain_id'],
        vice_captain_id=data['vice_captain_id']
    )
    
    db.session.add(team)
    db.session.flush()
    
    total_credits = 0
    for player_id in data['player_ids']:
        player = Player.query.get(player_id)
        if player:
            team_player = TeamPlayer(
                user_team_id=team.id,
                player_id=player_id
            )
            db.session.add(team_player)
            total_credits += player.credits
    
    team.total_credits = total_credits
    db.session.commit()
    
    return jsonify({
        'message': 'Team created successfully',
        'team_id': team.id
    }), 201

@api.route('/teams/my-teams', methods=['GET'])
@login_required
def get_my_teams():
    teams = UserTeam.query.filter_by(user_id=current_user.id).all()
    
    result = []
    for team in teams:
        players = Player.query.join(TeamPlayer).filter(TeamPlayer.user_team_id == team.id).all()
        result.append({
            'id': team.id,
            'name': team.name,
            'match': {
                'id': team.match.id,
                'team_a': team.match.team_a,
                'team_b': team.match.team_b
            },
            'captain': {'id': team.captain.id, 'name': team.captain.name} if team.captain else None,
            'vice_captain': {'id': team.vice_captain.id, 'name': team.vice_captain.name} if team.vice_captain else None,
            'total_credits': team.total_credits,
            'total_points': team.total_points,
            'players': [{'id': p.id, 'name': p.name, 'role': p.role, 'points': p.points} for p in players]
        })
    
    return jsonify(result), 200

@api.route('/contests', methods=['GET'])
def get_contests():
    match_id = request.args.get('match_id')
    
    if match_id:
        contests = Contest.query.filter_by(match_id=match_id).all()
    else:
        contests = Contest.query.all()
    
    return jsonify([{
        'id': contest.id,
        'name': contest.name,
        'match_id': contest.match_id,
        'entry_fee': contest.entry_fee,
        'prize_pool': contest.prize_pool,
        'max_entries': contest.max_entries,
        'current_entries': contest.current_entries,
        'status': contest.status
    } for contest in contests]), 200

@api.route('/contests/<int:contest_id>/join', methods=['POST'])
@login_required
def join_contest(contest_id):
    data = request.get_json()
    contest = Contest.query.get(contest_id)
    
    if not contest:
        return jsonify({'error': 'Contest not found'}), 404
    
    if contest.current_entries >= contest.max_entries:
        return jsonify({'error': 'Contest is full'}), 400
    
    if current_user.wallet_balance < contest.entry_fee:
        return jsonify({'error': 'Insufficient balance'}), 400
    
    entry = ContestEntry(
        contest_id=contest_id,
        user_id=current_user.id,
        user_team_id=data['team_id']
    )
    
    current_user.wallet_balance -= contest.entry_fee
    contest.current_entries += 1
    
    db.session.add(entry)
    db.session.commit()
    
    return jsonify({
        'message': 'Joined contest successfully',
        'new_balance': current_user.wallet_balance
    }), 201

@api.route('/contests/<int:contest_id>/leaderboard', methods=['GET'])
def get_leaderboard(contest_id):
    entries = ContestEntry.query.filter_by(contest_id=contest_id).all()
    
    leaderboard = []
    for entry in entries:
        leaderboard.append({
            'rank': entry.rank or 0,
            'username': entry.user.username,
            'team_name': entry.user_team.name,
            'points': entry.user_team.total_points,
            'winnings': entry.winnings
        })
    
    leaderboard.sort(key=lambda x: x['points'], reverse=True)
    for i, entry in enumerate(leaderboard, 1):
        entry['rank'] = i
    
    return jsonify(leaderboard), 200

@api.route('/wallet/add-funds', methods=['POST'])
@login_required
def add_funds():
    data = request.get_json()
    amount = data.get('amount', 0)
    
    if amount <= 0:
        return jsonify({'error': 'Invalid amount'}), 400
    
    current_user.wallet_balance += amount
    db.session.commit()
    
    return jsonify({
        'message': 'Funds added successfully',
        'new_balance': current_user.wallet_balance
    }), 200
