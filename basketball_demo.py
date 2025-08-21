from basketball_analyzer import BasketballAnalyzer, Position, GameResult
import random
from datetime import datetime, date, timedelta
import numpy as np

def generate_sample_basketball_database():
    """Generate a comprehensive sample basketball database"""
    analyzer = BasketballAnalyzer()
    
    # NBA Teams data (simplified sample)
    teams_data = [
        # Eastern Conference - Atlantic Division
        {'team_name': 'Boston Celtics', 'city': 'Boston', 'abbreviation': 'BOS', 
         'conference': 'Eastern', 'division': 'Atlantic', 'founded_year': 1946,
         'arena_name': 'TD Garden', 'head_coach': 'Joe Mazzulla'},
        {'team_name': 'Brooklyn Nets', 'city': 'Brooklyn', 'abbreviation': 'BKN',
         'conference': 'Eastern', 'division': 'Atlantic', 'founded_year': 1967,
         'arena_name': 'Barclays Center', 'head_coach': 'Jacque Vaughn'},
        {'team_name': 'New York Knicks', 'city': 'New York', 'abbreviation': 'NYK',
         'conference': 'Eastern', 'division': 'Atlantic', 'founded_year': 1946,
         'arena_name': 'Madison Square Garden', 'head_coach': 'Tom Thibodeau'},
        {'team_name': 'Philadelphia 76ers', 'city': 'Philadelphia', 'abbreviation': 'PHI',
         'conference': 'Eastern', 'division': 'Atlantic', 'founded_year': 1946,
         'arena_name': 'Wells Fargo Center', 'head_coach': 'Nick Nurse'},
        
        # Eastern Conference - Central Division  
        {'team_name': 'Chicago Bulls', 'city': 'Chicago', 'abbreviation': 'CHI',
         'conference': 'Eastern', 'division': 'Central', 'founded_year': 1966,
         'arena_name': 'United Center', 'head_coach': 'Billy Donovan'},
        {'team_name': 'Milwaukee Bucks', 'city': 'Milwaukee', 'abbreviation': 'MIL',
         'conference': 'Eastern', 'division': 'Central', 'founded_year': 1968,
         'arena_name': 'Fiserv Forum', 'head_coach': 'Adrian Griffin'},
        
        # Western Conference - Pacific Division
        {'team_name': 'Los Angeles Lakers', 'city': 'Los Angeles', 'abbreviation': 'LAL',
         'conference': 'Western', 'division': 'Pacific', 'founded_year': 1947,
         'arena_name': 'Crypto.com Arena', 'head_coach': 'Darvin Ham'},
        {'team_name': 'Golden State Warriors', 'city': 'San Francisco', 'abbreviation': 'GSW',
         'conference': 'Western', 'division': 'Pacific', 'founded_year': 1946,
         'arena_name': 'Chase Center', 'head_coach': 'Steve Kerr'},
        
        # Western Conference - Southwest Division
        {'team_name': 'Dallas Mavericks', 'city': 'Dallas', 'abbreviation': 'DAL',
         'conference': 'Western', 'division': 'Southwest', 'founded_year': 1980,
         'arena_name': 'American Airlines Center', 'head_coach': 'Jason Kidd'},
        {'team_name': 'San Antonio Spurs', 'city': 'San Antonio', 'abbreviation': 'SAS',
         'conference': 'Western', 'division': 'Southwest', 'founded_year': 1967,
         'arena_name': 'Frost Bank Center', 'head_coach': 'Gregg Popovich'}
    ]
    
    # Add teams to database
    print("Adding teams to database...")
    team_ids = {}
    
    for team_data in teams_data:
        team_id = analyzer.add_team(**team_data)
        team_ids[team_data['abbreviation']] = team_id
    
    print(f"Added {len(team_ids)} teams to database")
    
    # Sample players data with realistic stats
    players_data = [
        # Boston Celtics
        {'first_name': 'Jayson', 'last_name': 'Tatum', 'team_id': team_ids['BOS'],
         'position': 'SF', 'jersey_number': 0, 'height_inches': 80, 'weight_pounds': 210,
         'birth_date': '1998-03-03', 'years_experience': 6, 'college': 'Duke', 'salary': 32600060},
        {'first_name': 'Jaylen', 'last_name': 'Brown', 'team_id': team_ids['BOS'],
         'position': 'SG', 'jersey_number': 7, 'height_inches': 78, 'weight_pounds': 223,
         'birth_date': '1996-10-24', 'years_experience': 7, 'college': 'Georgia', 'salary': 26669643},
        {'first_name': 'Marcus', 'last_name': 'Smart', 'team_id': team_ids['BOS'],
         'position': 'PG', 'jersey_number': 36, 'height_inches': 76, 'weight_pounds': 220,
         'birth_date': '1994-03-06', 'years_experience': 9, 'college': 'Oklahoma State', 'salary': 17207317},
        
        # Brooklyn Nets  
        {'first_name': 'Mikal', 'last_name': 'Bridges', 'team_id': team_ids['BKN'],
         'position': 'SF', 'jersey_number': 1, 'height_inches': 79, 'weight_pounds': 209,
         'birth_date': '1996-08-30', 'years_experience': 5, 'college': 'Villanova', 'salary': 23300000},
        {'first_name': 'Nic', 'last_name': 'Claxton', 'team_id': team_ids['BKN'],
         'position': 'C', 'jersey_number': 33, 'height_inches': 83, 'weight_pounds': 215,
         'birth_date': '1999-04-17', 'years_experience': 4, 'college': 'Georgia', 'salary': 8500000},
        
        # New York Knicks
        {'first_name': 'Julius', 'last_name': 'Randle', 'team_id': team_ids['NYK'],
         'position': 'PF', 'jersey_number': 30, 'height_inches': 81, 'weight_pounds': 250,
         'birth_date': '1994-11-29', 'years_experience': 9, 'college': 'Kentucky', 'salary': 23760000},
        {'first_name': 'Jalen', 'last_name': 'Brunson', 'team_id': team_ids['NYK'],
         'position': 'PG', 'jersey_number': 11, 'height_inches': 74, 'weight_pounds': 190,
         'birth_date': '1996-08-31', 'years_experience': 5, 'college': 'Villanova', 'salary': 24960000},
        
        # Philadelphia 76ers
        {'first_name': 'Joel', 'last_name': 'Embiid', 'team_id': team_ids['PHI'],
         'position': 'C', 'jersey_number': 21, 'height_inches': 84, 'weight_pounds': 280,
         'birth_date': '1994-03-16', 'years_experience': 7, 'college': 'Kansas', 'salary': 47607350},
        {'first_name': 'Tyrese', 'last_name': 'Maxey', 'team_id': team_ids['PHI'],
         'position': 'PG', 'jersey_number': 0, 'height_inches': 74, 'weight_pounds': 200,
         'birth_date': '2000-11-04', 'years_experience': 3, 'college': 'Kentucky', 'salary': 2726880},
        
        # Chicago Bulls
        {'first_name': 'DeMar', 'last_name': 'DeRozan', 'team_id': team_ids['CHI'],
         'position': 'SF', 'jersey_number': 11, 'height_inches': 78, 'weight_pounds': 220,
         'birth_date': '1989-08-07', 'years_experience': 14, 'college': 'USC', 'salary': 27300000},
        {'first_name': 'Zach', 'last_name': 'LaVine', 'team_id': team_ids['CHI'],
         'position': 'SG', 'jersey_number': 8, 'height_inches': 77, 'weight_pounds': 200,
         'birth_date': '1995-03-10', 'years_experience': 9, 'college': 'UCLA', 'salary': 40064220},
        
        # Milwaukee Bucks
        {'first_name': 'Giannis', 'last_name': 'Antetokounmpo', 'team_id': team_ids['MIL'],
         'position': 'PF', 'jersey_number': 34, 'height_inches': 83, 'weight_pounds': 242,
         'birth_date': '1994-12-06', 'years_experience': 10, 'college': None, 'salary': 45640084},
        {'first_name': 'Damian', 'last_name': 'Lillard', 'team_id': team_ids['MIL'],
         'position': 'PG', 'jersey_number': 0, 'height_inches': 75, 'weight_pounds': 195,
         'birth_date': '1990-07-15', 'years_experience': 11, 'college': 'Weber State', 'salary': 45640084},
        
        # Los Angeles Lakers
        {'first_name': 'LeBron', 'last_name': 'James', 'team_id': team_ids['LAL'],
         'position': 'SF', 'jersey_number': 6, 'height_inches': 81, 'weight_pounds': 250,
         'birth_date': '1984-12-30', 'years_experience': 20, 'college': None, 'salary': 47607350},
        {'first_name': 'Anthony', 'last_name': 'Davis', 'team_id': team_ids['LAL'],
         'position': 'PF', 'jersey_number': 3, 'height_inches': 82, 'weight_pounds': 253,
         'birth_date': '1993-03-11', 'years_experience': 11, 'college': 'Kentucky', 'salary': 40600080},
        
        # Golden State Warriors
        {'first_name': 'Stephen', 'last_name': 'Curry', 'team_id': team_ids['GSW'],
         'position': 'PG', 'jersey_number': 30, 'height_inches': 75, 'weight_pounds': 185,
         'birth_date': '1988-03-14', 'years_experience': 14, 'college': 'Davidson', 'salary': 51915615},
        {'first_name': 'Klay', 'last_name': 'Thompson', 'team_id': team_ids['GSW'],
         'position': 'SG', 'jersey_number': 11, 'height_inches': 78, 'weight_pounds': 215,
         'birth_date': '1990-02-08', 'years_experience': 12, 'college': 'Washington State', 'salary': 43219440},
        
        # Dallas Mavericks
        {'first_name': 'Luka', 'last_name': 'Doncic', 'team_id': team_ids['DAL'],
         'position': 'PG', 'jersey_number': 77, 'height_inches': 79, 'weight_pounds': 230,
         'birth_date': '1999-02-28', 'years_experience': 5, 'college': None, 'salary': 40064220},
        {'first_name': 'Kristaps', 'last_name': 'Porzingis', 'team_id': team_ids['DAL'],
         'position': 'PF', 'jersey_number': 6, 'height_inches': 87, 'weight_pounds': 240,
         'birth_date': '1995-08-02', 'years_experience': 8, 'college': None, 'salary': 36016200},
        
        # San Antonio Spurs
        {'first_name': 'Victor', 'last_name': 'Wembanyama', 'team_id': team_ids['SAS'],
         'position': 'C', 'jersey_number': 1, 'height_inches': 88, 'weight_pounds': 210,
         'birth_date': '2004-01-04', 'years_experience': 0, 'college': None, 'salary': 12161560},
        {'first_name': 'Devin', 'last_name': 'Vassell', 'team_id': team_ids['SAS'],
         'position': 'SG', 'jersey_number': 24, 'height_inches': 77, 'weight_pounds': 200,
         'birth_date': '2000-08-23', 'years_experience': 3, 'college': 'Florida State', 'salary': 5821680}
    ]
    
    # Add players to database
    print("Adding players to database...")
    player_ids = {}
    
    for player_data in players_data:
        player_id = analyzer.add_player(**player_data)
        player_name = f"{player_data['first_name']} {player_data['last_name']}"
        player_ids[player_name] = player_id
    
    print(f"Added {len(player_ids)} players to database")
    
    # Generate games for 2023-24 season
    print("Generating games and statistics...")
    season = "2023-24"
    
    # Create realistic game schedule
    games_added = 0
    stats_added = 0
    
    # Each team plays others (simplified schedule)
    team_list = list(team_ids.items())
    
    # Generate about 30 games per team for demo
    for month in range(1, 5):  # Jan-Apr 2024
        for week in range(1, 5):
            for game_day in range(2):  # 2 games per week
                # Random matchup
                home_team_abbr, home_team_id = random.choice(team_list)
                away_team_abbr, away_team_id = random.choice(team_list)
                
                # Ensure teams are different
                while away_team_id == home_team_id:
                    away_team_abbr, away_team_id = random.choice(team_list)
                
                # Generate game date
                game_date = date(2024, month, min(28, week * 7 + game_day))
                
                # Generate realistic scores
                home_score = random.randint(95, 130)
                away_score = random.randint(95, 130)
                
                # Home team slight advantage
                if random.random() < 0.55:
                    if home_score <= away_score:
                        home_score = away_score + random.randint(1, 10)
                
                game_id = analyzer.add_game(
                    game_date=game_date.strftime('%Y-%m-%d'),
                    season=season,
                    home_team_id=home_team_id,
                    away_team_id=away_team_id,
                    home_score=home_score,
                    away_score=away_score,
                    attendance=random.randint(15000, 20000),
                    arena_name=f"{home_team_abbr} Arena"
                )
                
                games_added += 1
                
                # Generate player stats for this game
                for team_id, is_home in [(home_team_id, True), (away_team_id, False)]:
                    team_players = [(name, pid) for name, pid in player_ids.items() 
                                  if any(pd['team_id'] == team_id for pd in players_data 
                                        if f"{pd['first_name']} {pd['last_name']}" == name)]
                    
                    # Generate stats for 8-12 players per team
                    playing_players = random.sample(team_players, min(len(team_players), random.randint(8, 12)))
                    
                    for player_name, player_id in playing_players:
                        # Find player data for position-based stat generation
                        player_data = next((pd for pd in players_data 
                                          if f"{pd['first_name']} {pd['last_name']}" == player_name), None)
                        
                        if not player_data:
                            continue
                        
                        position = player_data['position']
                        
                        # Position-based stat ranges
                        if position == 'PG':
                            pts_range = (8, 25)
                            ast_range = (4, 12)
                            reb_range = (3, 8)
                        elif position == 'SG':
                            pts_range = (10, 30)
                            ast_range = (2, 6)
                            reb_range = (3, 6)
                        elif position in ['SF', 'PF']:
                            pts_range = (12, 28)
                            ast_range = (2, 8)
                            reb_range = (5, 12)
                        else:  # Center
                            pts_range = (8, 25)
                            ast_range = (1, 4)
                            reb_range = (6, 15)
                        
                        # Generate realistic stats
                        minutes = random.uniform(15, 40)
                        points = random.randint(*pts_range)
                        assists = random.randint(*ast_range)
                        total_rebounds = random.randint(*reb_range)
                        off_rebounds = random.randint(0, max(1, total_rebounds // 3))
                        def_rebounds = total_rebounds - off_rebounds
                        
                        # Field goals based on points
                        fg_attempts = random.randint(max(1, points // 3), points + 5)
                        fg_made = min(fg_attempts, max(1, points // 2 + random.randint(-2, 3)))
                        
                        # Three pointers
                        three_attempts = random.randint(0, min(8, fg_attempts // 2))
                        three_made = random.randint(0, three_attempts)
                        
                        # Free throws
                        ft_attempts = random.randint(0, 8)
                        ft_made = random.randint(0, ft_attempts)
                        
                        # Other stats
                        steals = random.randint(0, 4)
                        blocks = random.randint(0, 3) if position in ['PF', 'C'] else random.randint(0, 1)
                        turnovers = random.randint(0, 5)
                        fouls = random.randint(0, 6)
                        plus_minus = random.randint(-15, 15)
                        
                        analyzer.add_player_game_stats(
                            player_id=player_id,
                            game_id=game_id,
                            team_id=team_id,
                            minutes_played=minutes,
                            points=points,
                            fg_made=fg_made,
                            fg_attempted=fg_attempts,
                            three_made=three_made,
                            three_attempted=three_attempts,
                            ft_made=ft_made,
                            ft_attempted=ft_attempts,
                            off_rebounds=off_rebounds,
                            def_rebounds=def_rebounds,
                            assists=assists,
                            steals=steals,
                            blocks=blocks,
                            turnovers=turnovers,
                            fouls=fouls,
                            plus_minus=plus_minus,
                            started=random.choice([True, False])
                        )
                        
                        stats_added += 1
    
    print(f"Generated {games_added} games and {stats_added} player game statistics")
    return analyzer

def demonstrate_basketball_analysis():
    """Demonstrate comprehensive basketball analysis capabilities"""
    print("="*80)
    print("BASKETBALL STATISTICS ANALYZER")
    print("="*80)
    
    # Generate sample database
    print("\nGenerating sample basketball database...")
    analyzer = generate_sample_basketball_database()
    
    season = "2023-24"
    
    # Team standings
    print(f"\n1. TEAM STANDINGS - {season} SEASON")
    print("-" * 50)
    
    eastern_standings = analyzer.get_team_standings(season, "Eastern")
    western_standings = analyzer.get_team_standings(season, "Western")
    
    print("EASTERN CONFERENCE:")
    print(f"{'Rank':<4} {'Team':<20} {'W':<3} {'L':<3} {'Win%':<6} {'PPG':<6} {'Diff':<6}")
    print("-" * 50)
    
    for team in eastern_standings:
        print(f"{team['rank']:<4} {team['team_name'][:19]:<20} {team['wins']:<3} {team['losses']:<3} "
              f"{team['win_percentage']:<6.3f} {team['points_per_game']:<6.1f} {team['point_differential']:<6.1f}")
    
    print("\nWESTERN CONFERENCE:")
    print(f"{'Rank':<4} {'Team':<20} {'W':<3} {'L':<3} {'Win%':<6} {'PPG':<6} {'Diff':<6}")
    print("-" * 50)
    
    for team in western_standings:
        print(f"{team['rank']:<4} {team['team_name'][:19]:<20} {team['wins']:<3} {team['losses']:<3} "
              f"{team['win_percentage']:<6.3f} {team['points_per_game']:<6.1f} {team['point_differential']:<6.1f}")
    
    # League leaders
    print(f"\n2. LEAGUE LEADERS - {season} SEASON")
    print("-" * 50)
    
    categories = [
        ('points', 'SCORING'),
        ('rebounds', 'REBOUNDING'), 
        ('assists', 'ASSISTS'),
        ('steals', 'STEALS'),
        ('blocks', 'BLOCKS')
    ]
    
    for stat, title in categories:
        leaders = analyzer.get_league_leaders(season, stat, 5)
        
        if leaders:
            print(f"\n{title} LEADERS:")
            print(f"{'Player':<20} {'Team':<5} {'Avg':<6}")
            print("-" * 35)
            
            for leader in leaders:
                print(f"{leader['player_name'][:19]:<20} {leader['team_abbr']:<5} {leader['stat_value']:<6.1f}")
    
    # Shooting percentage leaders
    print(f"\nSHOOTING PERCENTAGE LEADERS:")
    shooting_categories = [
        ('field_goal_percentage', 'FG%'),
        ('three_point_percentage', '3P%'),
        ('free_throw_percentage', 'FT%')
    ]
    
    for stat, title in shooting_categories:
        leaders = analyzer.get_league_leaders(season, stat, 3)
        
        if leaders:
            print(f"\n{title}:")
            for i, leader in enumerate(leaders, 1):
                print(f"  {i}. {leader['player_name']} ({leader['team_abbr']}) - {leader['stat_value']:.3f}")
    
    # Individual player analysis
    print(f"\n3. INDIVIDUAL PLAYER ANALYSIS")
    print("-" * 50)
    
    # Get some star players for analysis
    star_players = [
        "LeBron James", "Stephen Curry", "Giannis Antetokounmpo", 
        "Luka Doncic", "Joel Embiid", "Jayson Tatum"
    ]
    
    cursor = analyzer.conn.cursor()
    
    for player_name in star_players[:3]:  # Analyze top 3
        # Get player ID
        first_name, last_name = player_name.split(' ', 1)
        cursor.execute('SELECT player_id FROM players WHERE first_name = ? AND last_name = ?', 
                      (first_name, last_name))
        result = cursor.fetchone()
        
        if result:
            player_id = result[0]
            stats = analyzer.get_player_season_stats(player_id, season)
            
            if stats:
                print(f"\n{player_name.upper()} ({stats['team_abbr']}) - {stats['position']}")
                print(f"Games: {stats['games_played']}, Minutes: {stats['minutes_per_game']}")
                print(f"PPG: {stats['points_per_game']}, RPG: {stats['rebounds_per_game']}, APG: {stats['assists_per_game']}")
                print(f"FG%: {stats['field_goal_percentage']:.3f}, 3P%: {stats['three_point_percentage']:.3f}, FT%: {stats['free_throw_percentage']:.3f}")
                print(f"PER: {stats['player_efficiency_rating']}, TS%: {stats['true_shooting_percentage']:.3f}, USG: {stats['usage_rate']}%")
    
    # Player comparison
    print(f"\n4. PLAYER COMPARISON")
    print("-" * 50)
    
    # Compare two stars
    cursor.execute('SELECT player_id FROM players WHERE first_name = ? AND last_name = ?', 
                  ('LeBron', 'James'))
    lebron_id = cursor.fetchone()
    
    cursor.execute('SELECT player_id FROM players WHERE first_name = ? AND last_name = ?', 
                  ('Stephen', 'Curry'))
    curry_id = cursor.fetchone()
    
    if lebron_id and curry_id:
        comparison = analyzer.compare_players(lebron_id[0], curry_id[0], season)
        
        if 'error' not in comparison:
            print(f"LEBRON JAMES vs STEPHEN CURRY")
            print(f"\nLeBron James ({comparison['player1']['team_abbr']}):")
            print(f"  PPG: {comparison['player1']['points_per_game']}, RPG: {comparison['player1']['rebounds_per_game']}, APG: {comparison['player1']['assists_per_game']}")
            print(f"  PER: {comparison['player1']['player_efficiency_rating']}, TS%: {comparison['player1']['true_shooting_percentage']:.3f}")
            
            print(f"\nStephen Curry ({comparison['player2']['team_abbr']}):")
            print(f"  PPG: {comparison['player2']['points_per_game']}, RPG: {comparison['player2']['rebounds_per_game']}, APG: {comparison['player2']['assists_per_game']}")
            print(f"  PER: {comparison['player2']['player_efficiency_rating']}, TS%: {comparison['player2']['true_shooting_percentage']:.3f}")
            
            print(f"\nLeBron's advantages: {', '.join(comparison['advantages']['player1'][:3])}")
            print(f"Curry's advantages: {', '.join(comparison['advantages']['player2'][:3])}")
    
    # Team analysis
    print(f"\n5. TEAM ANALYSIS")
    print("-" * 50)
    
    # Analyze top teams
    top_teams = eastern_standings[:2] + western_standings[:2]
    
    for team_standing in top_teams:
        cursor.execute('SELECT team_id FROM teams WHERE abbreviation = ?', (team_standing['team_abbr'],))
        team_result = cursor.fetchone()
        
        if team_result:
            team_stats = analyzer.get_team_season_stats(team_result[0], season)
            
            print(f"\n{team_stats['team_name'].upper()} ({team_stats['team_abbr']})")
            print(f"Record: {team_stats['wins']}-{team_stats['losses']} ({team_stats['win_percentage']:.3f})")
            print(f"PPG: {team_stats['points_per_game']}, Opp PPG: {team_stats['opponent_points_per_game']}")
            print(f"FG%: {team_stats['field_goal_percentage']:.3f}, 3P%: {team_stats['three_point_percentage']:.3f}")
            print(f"RPG: {team_stats['rebounds_per_game']}, APG: {team_stats['assists_per_game']}")
    
    # Player trends analysis
    print(f"\n6. PLAYER PERFORMANCE TRENDS")
    print("-" * 50)
    
    # Analyze trends for a star player
    cursor.execute('SELECT player_id FROM players WHERE first_name = ? AND last_name = ?', 
                  ('Giannis', 'Antetokounmpo'))
    giannis_result = cursor.fetchone()
    
    if giannis_result:
        trends = analyzer.analyze_player_trends(giannis_result[0], season, 10)
        
        if 'error' not in trends:
            print(f"GIANNIS ANTETOKOUNMPO - Last {trends['games_analyzed']} Games Analysis")
            print(f"\nRecent Averages:")
            print(f"  Points: {trends['recent_averages']['points']} (Season: {trends['season_averages']['points']})")
            print(f"  Rebounds: {trends['recent_averages']['rebounds']} (Season: {trends['season_averages']['rebounds']})")
            print(f"  Assists: {trends['recent_averages']['assists']} (Season: {trends['season_averages']['assists']})")
            
            print(f"\nTrend Analysis:")
            print(f"  Points trend: {trends['trends']['points_trend']}")
            print(f"  Consistency (Points Std Dev): {trends['trends']['consistency']['points_std']}")
    
    # Advanced metrics summary
    print(f"\n7. ADVANCED METRICS SUMMARY")
    print("-" * 50)
    
    # Show advanced stats for top performers
    print("TOP PERFORMERS BY ADVANCED METRICS:")
    
    cursor.execute('''
        SELECT p.first_name, p.last_name, t.abbreviation,
               AVG(pgs.points) as ppg,
               COUNT(pgs.game_id) as games
        FROM player_game_stats pgs
        JOIN players p ON pgs.player_id = p.player_id
        JOIN teams t ON pgs.team_id = t.team_id
        JOIN games g ON pgs.game_id = g.game_id
        WHERE g.season = ?
        GROUP BY pgs.player_id
        HAVING COUNT(pgs.game_id) >= 20
        ORDER BY ppg DESC
        LIMIT 5
    ''', (season,))
    
    top_scorers = cursor.fetchall()
    
    print(f"\nTop Scorers with Advanced Metrics:")
    print(f"{'Player':<20} {'Team':<5} {'PPG':<6} {'PER':<6} {'TS%':<6} {'USG%':<6}")
    print("-" * 55)
    
    for scorer in top_scorers:
        first_name, last_name, team_abbr, ppg, games = scorer
        
        cursor.execute('SELECT player_id FROM players WHERE first_name = ? AND last_name = ?', 
                      (first_name, last_name))
        player_result = cursor.fetchone()
        
        if player_result:
            player_id = player_result[0]
            per = analyzer.calculate_player_efficiency_rating(player_id, season)
            ts_pct = analyzer.calculate_true_shooting_percentage(player_id, season)
            
            cursor.execute('SELECT team_id FROM players WHERE player_id = ?', (player_id,))
            team_result = cursor.fetchone()
            
            if team_result:
                usage = analyzer.calculate_usage_rate(player_id, team_result[0], season)
                
                player_name = f"{first_name} {last_name}"
                print(f"{player_name[:19]:<20} {team_abbr:<5} {ppg:<6.1f} {per:<6.1f} {ts_pct:<6.3f} {usage:<6.1f}")
    
    # System statistics
    print(f"\n8. DATABASE STATISTICS")
    print("-" * 50)
    
    cursor.execute('SELECT COUNT(*) FROM teams')
    total_teams = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM players')
    total_players = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM games WHERE season = ?', (season,))
    total_games = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM player_game_stats pgs JOIN games g ON pgs.game_id = g.game_id WHERE g.season = ?', (season,))
    total_stats = cursor.fetchone()[0]
    
    cursor.execute('SELECT AVG(points) FROM player_game_stats pgs JOIN games g ON pgs.game_id = g.game_id WHERE g.season = ?', (season,))
    avg_points = cursor.fetchone()[0]
    
    print(f"Total Teams: {total_teams}")
    print(f"Total Players: {total_players}")
    print(f"Games in {season}: {total_games}")
    print(f"Player Game Stats: {total_stats}")
    print(f"Average Points per Game: {avg_points:.1f}")
    
    # Conference breakdown
    cursor.execute('SELECT conference, COUNT(*) FROM teams GROUP BY conference')
    conference_counts = cursor.fetchall()
    
    print(f"\nConference Breakdown:")
    for conf, count in conference_counts:
        print(f"  {conf}: {count} teams")
    
    # Position breakdown
    cursor.execute('SELECT position, COUNT(*) FROM players GROUP BY position')
    position_counts = cursor.fetchall()
    
    print(f"\nPlayer Positions:")
    for pos, count in position_counts:
        print(f"  {pos}: {count} players")
    
    analyzer.close()
    
    print(f"\nBasketball statistics analysis completed!")

if __name__ == "__main__":
    demonstrate_basketball_analysis()