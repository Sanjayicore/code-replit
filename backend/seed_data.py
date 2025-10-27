from backend.models import db, User, Match, Player, Contest
from datetime import datetime, timedelta

def seed_database():
    db.drop_all()
    db.create_all()
    
    admin = User(username='admin', email='admin@dream11.com')
    admin.set_password('admin123')
    admin.wallet_balance = 5000.0
    db.session.add(admin)
    
    demo_user = User(username='player1', email='player1@demo.com')
    demo_user.set_password('password')
    demo_user.wallet_balance = 2000.0
    db.session.add(demo_user)
    
    match1 = Match(
        team_a='India',
        team_b='Australia',
        match_date=datetime.now() + timedelta(days=2),
        venue='Melbourne Cricket Ground',
        status='upcoming'
    )
    db.session.add(match1)
    db.session.flush()
    
    india_players = [
        {'name': 'Rohit Sharma', 'role': 'Batsman', 'credits': 10.5},
        {'name': 'Virat Kohli', 'role': 'Batsman', 'credits': 11.0},
        {'name': 'KL Rahul', 'role': 'Wicket-Keeper', 'credits': 9.5},
        {'name': 'Hardik Pandya', 'role': 'All-Rounder', 'credits': 9.0},
        {'name': 'Ravindra Jadeja', 'role': 'All-Rounder', 'credits': 8.5},
        {'name': 'Jasprit Bumrah', 'role': 'Bowler', 'credits': 9.5},
        {'name': 'Mohammed Shami', 'role': 'Bowler', 'credits': 8.5},
        {'name': 'Kuldeep Yadav', 'role': 'Bowler', 'credits': 7.5},
        {'name': 'Shubman Gill', 'role': 'Batsman', 'credits': 9.0},
        {'name': 'Ishan Kishan', 'role': 'Wicket-Keeper', 'credits': 8.0},
        {'name': 'Axar Patel', 'role': 'All-Rounder', 'credits': 7.0},
    ]
    
    australia_players = [
        {'name': 'David Warner', 'role': 'Batsman', 'credits': 10.0},
        {'name': 'Steve Smith', 'role': 'Batsman', 'credits': 10.5},
        {'name': 'Alex Carey', 'role': 'Wicket-Keeper', 'credits': 8.5},
        {'name': 'Glenn Maxwell', 'role': 'All-Rounder', 'credits': 9.5},
        {'name': 'Mitchell Starc', 'role': 'Bowler', 'credits': 9.0},
        {'name': 'Pat Cummins', 'role': 'All-Rounder', 'credits': 9.5},
        {'name': 'Josh Hazlewood', 'role': 'Bowler', 'credits': 8.5},
        {'name': 'Adam Zampa', 'role': 'Bowler', 'credits': 7.5},
        {'name': 'Travis Head', 'role': 'Batsman', 'credits': 9.0},
        {'name': 'Marcus Stoinis', 'role': 'All-Rounder', 'credits': 8.0},
        {'name': 'Marnus Labuschagne', 'role': 'Batsman', 'credits': 9.5},
    ]
    
    for player_data in india_players:
        player = Player(
            name=player_data['name'],
            team='India',
            role=player_data['role'],
            credits=player_data['credits'],
            match_id=match1.id
        )
        db.session.add(player)
    
    for player_data in australia_players:
        player = Player(
            name=player_data['name'],
            team='Australia',
            role=player_data['role'],
            credits=player_data['credits'],
            match_id=match1.id
        )
        db.session.add(player)
    
    contest1 = Contest(
        name='Mega Contest - Win Big',
        match_id=match1.id,
        entry_fee=50.0,
        prize_pool=10000.0,
        max_entries=1000
    )
    db.session.add(contest1)
    
    contest2 = Contest(
        name='Practice Contest - Free Entry',
        match_id=match1.id,
        entry_fee=0.0,
        prize_pool=0.0,
        max_entries=10000
    )
    db.session.add(contest2)
    
    contest3 = Contest(
        name='Premium Contest',
        match_id=match1.id,
        entry_fee=200.0,
        prize_pool=50000.0,
        max_entries=500
    )
    db.session.add(contest3)
    
    match2 = Match(
        team_a='England',
        team_b='Pakistan',
        match_date=datetime.now() + timedelta(days=3),
        venue='Lords Cricket Ground',
        status='upcoming'
    )
    db.session.add(match2)
    
    db.session.commit()
    print("Database seeded successfully!")
