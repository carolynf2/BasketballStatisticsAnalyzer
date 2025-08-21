import sqlite3
import pandas as pd
import numpy as np
from datetime import datetime, date, timedelta
from typing import Dict, List, Any, Tuple, Optional
from dataclasses import dataclass
from enum import Enum
import json
import math
import statistics

class Position(Enum):
    POINT_GUARD = "PG"
    SHOOTING_GUARD = "SG"
    SMALL_FORWARD = "SF"
    POWER_FORWARD = "PF"
    CENTER = "C"

class GameResult(Enum):
    WIN = "W"
    LOSS = "L"

@dataclass
class PlayerStats:
    player_id: int
    game_id: int
    minutes_played: float
    points: int
    field_goals_made: int
    field_goals_attempted: int
    three_pointers_made: int
    three_pointers_attempted: int
    free_throws_made: int
    free_throws_attempted: int
    offensive_rebounds: int
    defensive_rebounds: int
    assists: int
    steals: int
    blocks: int
    turnovers: int
    personal_fouls: int
    plus_minus: int

@dataclass
class AdvancedMetrics:
    player_id: int
    season: str
    games_played: int
    player_efficiency_rating: float
    true_shooting_percentage: float
    effective_field_goal_percentage: float
    usage_rate: float
    assist_percentage: float
    turnover_percentage: float
    steal_percentage: float
    block_percentage: float
    defensive_rating: float
    offensive_rating: float
    box_plus_minus: float

class BasketballAnalyzer:
    def __init__(self, db_path: str = "basketball_stats.db"):
        """Initialize basketball statistics analyzer"""
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.create_tables()
    
    def create_tables(self):
        """Create database schema for basketball statistics"""
        cursor = self.conn.cursor()
        
        # Teams table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS teams (
                team_id INTEGER PRIMARY KEY AUTOINCREMENT,
                team_name TEXT NOT NULL UNIQUE,
                city TEXT NOT NULL,
                abbreviation TEXT NOT NULL UNIQUE,
                conference TEXT NOT NULL,
                division TEXT NOT NULL,
                founded_year INTEGER,
                arena_name TEXT,
                head_coach TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Players table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS players (
                player_id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                team_id INTEGER,
                position TEXT NOT NULL,
                jersey_number INTEGER,
                height_inches INTEGER,
                weight_pounds INTEGER,
                birth_date DATE,
                years_experience INTEGER,
                college TEXT,
                salary REAL,
                is_active BOOLEAN DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (team_id) REFERENCES teams(team_id)
            )
        ''')
        
        # Games table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS games (
                game_id INTEGER PRIMARY KEY AUTOINCREMENT,
                game_date DATE NOT NULL,
                season TEXT NOT NULL,
                game_type TEXT DEFAULT 'regular', -- regular, playoff
                home_team_id INTEGER NOT NULL,
                away_team_id INTEGER NOT NULL,
                home_score INTEGER,
                away_score INTEGER,
                overtime_periods INTEGER DEFAULT 0,
                attendance INTEGER,
                arena_name TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (home_team_id) REFERENCES teams(team_id),
                FOREIGN KEY (away_team_id) REFERENCES teams(team_id)
            )
        ''')
        
        # Player game statistics
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS player_game_stats (
                stat_id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_id INTEGER NOT NULL,
                game_id INTEGER NOT NULL,
                team_id INTEGER NOT NULL,
                minutes_played REAL DEFAULT 0,
                points INTEGER DEFAULT 0,
                field_goals_made INTEGER DEFAULT 0,
                field_goals_attempted INTEGER DEFAULT 0,
                three_pointers_made INTEGER DEFAULT 0,
                three_pointers_attempted INTEGER DEFAULT 0,
                free_throws_made INTEGER DEFAULT 0,
                free_throws_attempted INTEGER DEFAULT 0,
                offensive_rebounds INTEGER DEFAULT 0,
                defensive_rebounds INTEGER DEFAULT 0,
                assists INTEGER DEFAULT 0,
                steals INTEGER DEFAULT 0,
                blocks INTEGER DEFAULT 0,
                turnovers INTEGER DEFAULT 0,
                personal_fouls INTEGER DEFAULT 0,
                plus_minus INTEGER DEFAULT 0,
                started BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (player_id) REFERENCES players(player_id),
                FOREIGN KEY (game_id) REFERENCES games(game_id),
                FOREIGN KEY (team_id) REFERENCES teams(team_id),
                UNIQUE(player_id, game_id)
            )
        ''')
        
        # Team game statistics
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS team_game_stats (
                stat_id INTEGER PRIMARY KEY AUTOINCREMENT,
                team_id INTEGER NOT NULL,
                game_id INTEGER NOT NULL,
                is_home BOOLEAN NOT NULL,
                points INTEGER DEFAULT 0,
                field_goals_made INTEGER DEFAULT 0,
                field_goals_attempted INTEGER DEFAULT 0,
                three_pointers_made INTEGER DEFAULT 0,
                three_pointers_attempted INTEGER DEFAULT 0,
                free_throws_made INTEGER DEFAULT 0,
                free_throws_attempted INTEGER DEFAULT 0,
                offensive_rebounds INTEGER DEFAULT 0,
                defensive_rebounds INTEGER DEFAULT 0,
                assists INTEGER DEFAULT 0,
                steals INTEGER DEFAULT 0,
                blocks INTEGER DEFAULT 0,
                turnovers INTEGER DEFAULT 0,
                personal_fouls INTEGER DEFAULT 0,
                fast_break_points INTEGER DEFAULT 0,
                points_in_paint INTEGER DEFAULT 0,
                second_chance_points INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (team_id) REFERENCES teams(team_id),
                FOREIGN KEY (game_id) REFERENCES games(game_id),
                UNIQUE(team_id, game_id)
            )
        ''')
        
        # Season statistics summary
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS season_stats (
                stat_id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_id INTEGER,
                team_id INTEGER,
                season TEXT NOT NULL,
                games_played INTEGER DEFAULT 0,
                games_started INTEGER DEFAULT 0,
                minutes_per_game REAL DEFAULT 0,
                points_per_game REAL DEFAULT 0,
                rebounds_per_game REAL DEFAULT 0,
                assists_per_game REAL DEFAULT 0,
                steals_per_game REAL DEFAULT 0,
                blocks_per_game REAL DEFAULT 0,
                field_goal_percentage REAL DEFAULT 0,
                three_point_percentage REAL DEFAULT 0,
                free_throw_percentage REAL DEFAULT 0,
                player_efficiency_rating REAL DEFAULT 0,
                true_shooting_percentage REAL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (player_id) REFERENCES players(player_id),
                FOREIGN KEY (team_id) REFERENCES teams(team_id)
            )
        ''')
        
        # Advanced metrics table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS advanced_metrics (
                metric_id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_id INTEGER,
                team_id INTEGER,
                season TEXT NOT NULL,
                usage_rate REAL DEFAULT 0,
                assist_percentage REAL DEFAULT 0,
                turnover_percentage REAL DEFAULT 0,
                steal_percentage REAL DEFAULT 0,
                block_percentage REAL DEFAULT 0,
                offensive_rating REAL DEFAULT 0,
                defensive_rating REAL DEFAULT 0,
                box_plus_minus REAL DEFAULT 0,
                value_over_replacement REAL DEFAULT 0,
                win_shares REAL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (player_id) REFERENCES players(player_id),
                FOREIGN KEY (team_id) REFERENCES teams(team_id)
            )
        ''')
        
        self.conn.commit()
    
    def add_team(self, team_name: str, city: str, abbreviation: str, 
                 conference: str, division: str, founded_year: int = None,
                 arena_name: str = None, head_coach: str = None) -> int:
        """Add a team to the database"""
        cursor = self.conn.cursor()
        
        cursor.execute('''
            INSERT OR IGNORE INTO teams 
            (team_name, city, abbreviation, conference, division, founded_year, arena_name, head_coach)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (team_name, city, abbreviation, conference, division, founded_year, arena_name, head_coach))
        
        self.conn.commit()
        
        if cursor.lastrowid == 0:
            cursor.execute('SELECT team_id FROM teams WHERE abbreviation = ?', (abbreviation,))
            return cursor.fetchone()[0]
        
        return cursor.lastrowid
    
    def add_player(self, first_name: str, last_name: str, team_id: int,
                   position: str, jersey_number: int = None, height_inches: int = None,
                   weight_pounds: int = None, birth_date: str = None,
                   years_experience: int = None, college: str = None,
                   salary: float = None) -> int:
        """Add a player to the database"""
        cursor = self.conn.cursor()
        
        cursor.execute('''
            INSERT INTO players 
            (first_name, last_name, team_id, position, jersey_number, 
             height_inches, weight_pounds, birth_date, years_experience, college, salary)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (first_name, last_name, team_id, position, jersey_number,
              height_inches, weight_pounds, birth_date, years_experience, college, salary))
        
        self.conn.commit()
        return cursor.lastrowid
    
    def add_game(self, game_date: str, season: str, home_team_id: int, away_team_id: int,
                 home_score: int = None, away_score: int = None, game_type: str = 'regular',
                 overtime_periods: int = 0, attendance: int = None, arena_name: str = None) -> int:
        """Add a game to the database"""
        cursor = self.conn.cursor()
        
        cursor.execute('''
            INSERT INTO games 
            (game_date, season, game_type, home_team_id, away_team_id, 
             home_score, away_score, overtime_periods, attendance, arena_name)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (game_date, season, game_type, home_team_id, away_team_id,
              home_score, away_score, overtime_periods, attendance, arena_name))
        
        self.conn.commit()
        return cursor.lastrowid
    
    def add_player_game_stats(self, player_id: int, game_id: int, team_id: int,
                              minutes_played: float = 0, points: int = 0,
                              fg_made: int = 0, fg_attempted: int = 0,
                              three_made: int = 0, three_attempted: int = 0,
                              ft_made: int = 0, ft_attempted: int = 0,
                              off_rebounds: int = 0, def_rebounds: int = 0,
                              assists: int = 0, steals: int = 0, blocks: int = 0,
                              turnovers: int = 0, fouls: int = 0, plus_minus: int = 0,
                              started: bool = False) -> int:
        """Add player game statistics"""
        cursor = self.conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO player_game_stats 
            (player_id, game_id, team_id, minutes_played, points,
             field_goals_made, field_goals_attempted, three_pointers_made, three_pointers_attempted,
             free_throws_made, free_throws_attempted, offensive_rebounds, defensive_rebounds,
             assists, steals, blocks, turnovers, personal_fouls, plus_minus, started)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (player_id, game_id, team_id, minutes_played, points,
              fg_made, fg_attempted, three_made, three_attempted,
              ft_made, ft_attempted, off_rebounds, def_rebounds,
              assists, steals, blocks, turnovers, fouls, plus_minus, started))
        
        self.conn.commit()
        return cursor.lastrowid
    
    def calculate_player_efficiency_rating(self, player_id: int, season: str) -> float:
        """Calculate Player Efficiency Rating (PER)"""
        cursor = self.conn.cursor()
        
        # Get player stats for the season
        cursor.execute('''
            SELECT SUM(points), SUM(field_goals_made), SUM(field_goals_attempted),
                   SUM(free_throws_made), SUM(free_throws_attempted), SUM(offensive_rebounds),
                   SUM(defensive_rebounds), SUM(assists), SUM(steals), SUM(blocks),
                   SUM(turnovers), SUM(personal_fouls), SUM(minutes_played)
            FROM player_game_stats pgs
            JOIN games g ON pgs.game_id = g.game_id
            WHERE pgs.player_id = ? AND g.season = ?
        ''', (player_id, season))
        
        stats = cursor.fetchone()
        if not stats or stats[12] == 0:  # No minutes played
            return 0.0
        
        pts, fgm, fga, ftm, fta, orb, drb, ast, stl, blk, tov, pf, mp = stats
        
        # Simplified PER calculation
        per = (pts + orb + drb + ast + stl + blk - (fga - fgm) - (fta - ftm) - tov) / mp * 15
        return max(0, per)
    
    def calculate_true_shooting_percentage(self, player_id: int, season: str) -> float:
        """Calculate True Shooting Percentage"""
        cursor = self.conn.cursor()
        
        cursor.execute('''
            SELECT SUM(points), SUM(field_goals_attempted), SUM(free_throws_attempted)
            FROM player_game_stats pgs
            JOIN games g ON pgs.game_id = g.game_id
            WHERE pgs.player_id = ? AND g.season = ?
        ''', (player_id, season))
        
        stats = cursor.fetchone()
        if not stats:
            return 0.0
        
        pts, fga, fta = stats
        
        if fga == 0 and fta == 0:
            return 0.0
        
        # TS% = Points / (2 * (FGA + 0.44 * FTA))
        ts_percentage = pts / (2 * (fga + 0.44 * fta)) if (fga + 0.44 * fta) > 0 else 0
        return min(1.0, ts_percentage)
    
    def calculate_usage_rate(self, player_id: int, team_id: int, season: str) -> float:
        """Calculate Usage Rate"""
        cursor = self.conn.cursor()
        
        # Player stats
        cursor.execute('''
            SELECT SUM(field_goals_attempted), SUM(free_throws_attempted), 
                   SUM(turnovers), SUM(minutes_played)
            FROM player_game_stats pgs
            JOIN games g ON pgs.game_id = g.game_id
            WHERE pgs.player_id = ? AND g.season = ?
        ''', (player_id, season))
        
        player_stats = cursor.fetchone()
        if not player_stats:
            return 0.0
        
        p_fga, p_fta, p_tov, p_mp = player_stats
        
        # Team stats for the season (approximation)
        cursor.execute('''
            SELECT SUM(field_goals_attempted), SUM(free_throws_attempted), 
                   SUM(turnovers), COUNT(*) * 240
            FROM team_game_stats tgs
            JOIN games g ON tgs.game_id = g.game_id
            WHERE tgs.team_id = ? AND g.season = ?
        ''', (team_id, season))
        
        team_stats = cursor.fetchone()
        if not team_stats:
            return 0.0
        
        t_fga, t_fta, t_tov, t_mp = team_stats
        
        if p_mp == 0 or t_mp == 0:
            return 0.0
        
        # Usage Rate = 100 * ((Player's possessions used) / (Team possessions))
        player_possessions = p_fga + 0.44 * p_fta + p_tov
        team_possessions = t_fga + 0.44 * t_fta + t_tov
        
        usage_rate = 100 * (player_possessions / (p_mp / 5)) / (team_possessions / (t_mp / 5)) if team_possessions > 0 else 0
        return min(100.0, usage_rate)
    
    def get_player_season_stats(self, player_id: int, season: str) -> Dict[str, Any]:
        """Get comprehensive season statistics for a player"""
        cursor = self.conn.cursor()
        
        # Basic stats
        cursor.execute('''
            SELECT p.first_name, p.last_name, p.position, t.team_name, t.abbreviation,
                   COUNT(pgs.game_id) as games_played,
                   AVG(pgs.minutes_played) as mpg,
                   AVG(pgs.points) as ppg,
                   AVG(pgs.offensive_rebounds + pgs.defensive_rebounds) as rpg,
                   AVG(pgs.assists) as apg,
                   AVG(pgs.steals) as spg,
                   AVG(pgs.blocks) as bpg,
                   AVG(pgs.turnovers) as tpg,
                   CASE WHEN SUM(pgs.field_goals_attempted) > 0 
                        THEN CAST(SUM(pgs.field_goals_made) AS FLOAT) / SUM(pgs.field_goals_attempted)
                        ELSE 0 END as fg_pct,
                   CASE WHEN SUM(pgs.three_pointers_attempted) > 0 
                        THEN CAST(SUM(pgs.three_pointers_made) AS FLOAT) / SUM(pgs.three_pointers_attempted)
                        ELSE 0 END as three_pct,
                   CASE WHEN SUM(pgs.free_throws_attempted) > 0 
                        THEN CAST(SUM(pgs.free_throws_made) AS FLOAT) / SUM(pgs.free_throws_attempted)
                        ELSE 0 END as ft_pct
            FROM player_game_stats pgs
            JOIN players p ON pgs.player_id = p.player_id
            JOIN teams t ON pgs.team_id = t.team_id
            JOIN games g ON pgs.game_id = g.game_id
            WHERE pgs.player_id = ? AND g.season = ?
            GROUP BY pgs.player_id
        ''', (player_id, season))
        
        result = cursor.fetchone()
        if not result:
            return {}
        
        stats = {
            'player_name': f"{result[0]} {result[1]}",
            'position': result[2],
            'team': result[3],
            'team_abbr': result[4],
            'games_played': result[5],
            'minutes_per_game': round(result[6], 1),
            'points_per_game': round(result[7], 1),
            'rebounds_per_game': round(result[8], 1),
            'assists_per_game': round(result[9], 1),
            'steals_per_game': round(result[10], 1),
            'blocks_per_game': round(result[11], 1),
            'turnovers_per_game': round(result[12], 1),
            'field_goal_percentage': round(result[13], 3),
            'three_point_percentage': round(result[14], 3),
            'free_throw_percentage': round(result[15], 3)
        }
        
        # Advanced metrics
        stats['player_efficiency_rating'] = round(self.calculate_player_efficiency_rating(player_id, season), 2)
        stats['true_shooting_percentage'] = round(self.calculate_true_shooting_percentage(player_id, season), 3)
        stats['usage_rate'] = round(self.calculate_usage_rate(player_id, cursor.execute('SELECT team_id FROM players WHERE player_id = ?', (player_id,)).fetchone()[0], season), 1)
        
        return stats
    
    def get_team_season_stats(self, team_id: int, season: str) -> Dict[str, Any]:
        """Get comprehensive season statistics for a team"""
        cursor = self.conn.cursor()
        
        # Team record
        cursor.execute('''
            SELECT 
                SUM(CASE WHEN (tgs.is_home = 1 AND g.home_score > g.away_score) OR 
                              (tgs.is_home = 0 AND g.away_score > g.home_score) THEN 1 ELSE 0 END) as wins,
                SUM(CASE WHEN (tgs.is_home = 1 AND g.home_score < g.away_score) OR 
                              (tgs.is_home = 0 AND g.away_score < g.home_score) THEN 1 ELSE 0 END) as losses,
                COUNT(*) as games_played
            FROM team_game_stats tgs
            JOIN games g ON tgs.game_id = g.game_id
            WHERE tgs.team_id = ? AND g.season = ? AND g.home_score IS NOT NULL
        ''', (team_id, season))
        
        record = cursor.fetchone()
        wins, losses, games = record if record else (0, 0, 0)
        
        # Team averages
        cursor.execute('''
            SELECT t.team_name, t.abbreviation,
                   AVG(tgs.points) as ppg,
                   AVG(tgs.field_goals_made) as fgm_pg,
                   AVG(tgs.field_goals_attempted) as fga_pg,
                   AVG(tgs.three_pointers_made) as tpm_pg,
                   AVG(tgs.three_pointers_attempted) as tpa_pg,
                   AVG(tgs.offensive_rebounds + tgs.defensive_rebounds) as rpg,
                   AVG(tgs.assists) as apg,
                   AVG(tgs.steals) as spg,
                   AVG(tgs.blocks) as bpg,
                   AVG(tgs.turnovers) as tpg
            FROM team_game_stats tgs
            JOIN teams t ON tgs.team_id = t.team_id
            JOIN games g ON tgs.game_id = g.game_id
            WHERE tgs.team_id = ? AND g.season = ?
            GROUP BY tgs.team_id
        ''', (team_id, season))
        
        stats_result = cursor.fetchone()
        if not stats_result:
            return {}
        
        return {
            'team_name': stats_result[0],
            'team_abbr': stats_result[1],
            'season': season,
            'wins': wins,
            'losses': losses,
            'games_played': games,
            'win_percentage': round(wins / games, 3) if games > 0 else 0,
            'points_per_game': round(stats_result[2], 1),
            'field_goals_made_per_game': round(stats_result[3], 1),
            'field_goals_attempted_per_game': round(stats_result[4], 1),
            'field_goal_percentage': round(stats_result[3] / stats_result[4], 3) if stats_result[4] > 0 else 0,
            'three_pointers_made_per_game': round(stats_result[5], 1),
            'three_pointers_attempted_per_game': round(stats_result[6], 1),
            'three_point_percentage': round(stats_result[5] / stats_result[6], 3) if stats_result[6] > 0 else 0,
            'rebounds_per_game': round(stats_result[7], 1),
            'assists_per_game': round(stats_result[8], 1),
            'steals_per_game': round(stats_result[9], 1),
            'blocks_per_game': round(stats_result[10], 1),
            'turnovers_per_game': round(stats_result[11], 1)
        }
    
    def get_league_leaders(self, season: str, stat_category: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get league leaders in a specific statistical category"""
        cursor = self.conn.cursor()
        
        stat_queries = {
            'points': 'AVG(pgs.points)',
            'rebounds': 'AVG(pgs.offensive_rebounds + pgs.defensive_rebounds)',
            'assists': 'AVG(pgs.assists)',
            'steals': 'AVG(pgs.steals)',
            'blocks': 'AVG(pgs.blocks)',
            'field_goal_percentage': 'CAST(SUM(pgs.field_goals_made) AS FLOAT) / SUM(pgs.field_goals_attempted)',
            'three_point_percentage': 'CAST(SUM(pgs.three_pointers_made) AS FLOAT) / SUM(pgs.three_pointers_attempted)',
            'free_throw_percentage': 'CAST(SUM(pgs.free_throws_made) AS FLOAT) / SUM(pgs.free_throws_attempted)'
        }
        
        if stat_category not in stat_queries:
            return []
        
        min_games = 5  # Minimum games for qualification  
        min_attempts = 10 if 'percentage' in stat_category else 0
        
        query = f'''
            SELECT p.first_name, p.last_name, p.position, t.team_name, t.abbreviation,
                   COUNT(pgs.game_id) as games_played,
                   {stat_queries[stat_category]} as stat_value
            FROM player_game_stats pgs
            JOIN players p ON pgs.player_id = p.player_id
            JOIN teams t ON pgs.team_id = t.team_id
            JOIN games g ON pgs.game_id = g.game_id
            WHERE g.season = ?
            GROUP BY pgs.player_id
        '''
        
        if 'percentage' in stat_category:
            if 'field_goal' in stat_category:
                query += ' HAVING SUM(pgs.field_goals_attempted) >= ?'
            elif 'three_point' in stat_category:
                query += ' HAVING SUM(pgs.three_pointers_attempted) >= ?'
            elif 'free_throw' in stat_category:
                query += ' HAVING SUM(pgs.free_throws_attempted) >= ?'
            
            query += f''' AND COUNT(pgs.game_id) >= {min_games} AND stat_value IS NOT NULL
                ORDER BY stat_value DESC
                LIMIT ?
            '''
            cursor.execute(query, (season, min_attempts, limit))
        else:
            query += f'''
                HAVING COUNT(pgs.game_id) >= {min_games}
                ORDER BY stat_value DESC
                LIMIT ?
            '''
            cursor.execute(query, (season, limit))
        
        results = cursor.fetchall()
        leaders = []
        
        for result in results:
            leaders.append({
                'player_name': f"{result[0]} {result[1]}",
                'position': result[2],
                'team': result[3],
                'team_abbr': result[4],
                'games_played': result[5],
                'stat_value': round(result[6], 1 if 'percentage' not in stat_category else 3)
            })
        
        return leaders
    
    def analyze_player_trends(self, player_id: int, season: str, last_n_games: int = 10) -> Dict[str, Any]:
        """Analyze player performance trends over recent games"""
        cursor = self.conn.cursor()
        
        # Get recent games
        cursor.execute('''
            SELECT g.game_date, pgs.points, pgs.offensive_rebounds + pgs.defensive_rebounds as rebounds,
                   pgs.assists, pgs.minutes_played, pgs.field_goals_made, pgs.field_goals_attempted,
                   pgs.three_pointers_made, pgs.three_pointers_attempted
            FROM player_game_stats pgs
            JOIN games g ON pgs.game_id = g.game_id
            WHERE pgs.player_id = ? AND g.season = ?
            ORDER BY g.game_date DESC
            LIMIT ?
        ''', (player_id, season, last_n_games))
        
        recent_games = cursor.fetchall()
        if len(recent_games) < 5:
            return {'error': 'Insufficient game data for trend analysis'}
        
        # Calculate trends
        points = [game[1] for game in recent_games]
        rebounds = [game[2] for game in recent_games]
        assists = [game[3] for game in recent_games]
        minutes = [game[4] for game in recent_games]
        
        # Get season averages for comparison
        season_stats = self.get_player_season_stats(player_id, season)
        
        return {
            'games_analyzed': len(recent_games),
            'recent_averages': {
                'points': round(statistics.mean(points), 1),
                'rebounds': round(statistics.mean(rebounds), 1),
                'assists': round(statistics.mean(assists), 1),
                'minutes': round(statistics.mean(minutes), 1)
            },
            'season_averages': {
                'points': season_stats.get('points_per_game', 0),
                'rebounds': season_stats.get('rebounds_per_game', 0),
                'assists': season_stats.get('assists_per_game', 0),
                'minutes': season_stats.get('minutes_per_game', 0)
            },
            'trends': {
                'points_trend': 'improving' if statistics.mean(points[:5]) > statistics.mean(points[-5:]) else 'declining',
                'consistency': {
                    'points_std': round(statistics.stdev(points), 1) if len(points) > 1 else 0,
                    'rebounds_std': round(statistics.stdev(rebounds), 1) if len(rebounds) > 1 else 0,
                    'assists_std': round(statistics.stdev(assists), 1) if len(assists) > 1 else 0
                }
            }
        }
    
    def compare_players(self, player1_id: int, player2_id: int, season: str) -> Dict[str, Any]:
        """Compare statistics between two players"""
        player1_stats = self.get_player_season_stats(player1_id, season)
        player2_stats = self.get_player_season_stats(player2_id, season)
        
        if not player1_stats or not player2_stats:
            return {'error': 'One or both players not found for the specified season'}
        
        comparison_categories = [
            'points_per_game', 'rebounds_per_game', 'assists_per_game',
            'field_goal_percentage', 'three_point_percentage', 'free_throw_percentage',
            'player_efficiency_rating', 'true_shooting_percentage'
        ]
        
        comparison = {
            'player1': player1_stats,
            'player2': player2_stats,
            'advantages': {
                'player1': [],
                'player2': []
            }
        }
        
        for category in comparison_categories:
            if category in player1_stats and category in player2_stats:
                if player1_stats[category] > player2_stats[category]:
                    comparison['advantages']['player1'].append(category)
                elif player2_stats[category] > player1_stats[category]:
                    comparison['advantages']['player2'].append(category)
        
        return comparison
    
    def get_team_standings(self, season: str, conference: str = None) -> List[Dict[str, Any]]:
        """Get team standings for a season"""
        cursor = self.conn.cursor()
        
        base_query = '''
            SELECT t.team_name, t.abbreviation, t.conference, t.division,
                   SUM(CASE WHEN (tgs.is_home = 1 AND g.home_score > g.away_score) OR 
                                 (tgs.is_home = 0 AND g.away_score > g.home_score) THEN 1 ELSE 0 END) as wins,
                   SUM(CASE WHEN (tgs.is_home = 1 AND g.home_score < g.away_score) OR 
                                 (tgs.is_home = 0 AND g.away_score < g.home_score) THEN 1 ELSE 0 END) as losses,
                   COUNT(*) as games_played,
                   AVG(tgs.points) as ppg,
                   AVG(CASE WHEN tgs.is_home = 1 THEN g.away_score ELSE g.home_score END) as opp_ppg
            FROM team_game_stats tgs
            JOIN teams t ON tgs.team_id = t.team_id
            JOIN games g ON tgs.game_id = g.game_id
            WHERE g.season = ? AND g.home_score IS NOT NULL
        '''
        
        params = [season]
        if conference:
            base_query += ' AND t.conference = ?'
            params.append(conference)
        
        base_query += '''
            GROUP BY tgs.team_id
            ORDER BY wins DESC, (CAST(wins AS FLOAT) / (wins + losses)) DESC
        '''
        
        cursor.execute(base_query, params)
        results = cursor.fetchall()
        
        standings = []
        for i, result in enumerate(results, 1):
            team_name, abbr, conf, div, wins, losses, games, ppg, opp_ppg = result
            win_pct = wins / (wins + losses) if (wins + losses) > 0 else 0
            
            standings.append({
                'rank': i,
                'team_name': team_name,
                'team_abbr': abbr,
                'conference': conf,
                'division': div,
                'wins': wins,
                'losses': losses,
                'win_percentage': round(win_pct, 3),
                'points_per_game': round(ppg, 1),
                'opponent_points_per_game': round(opp_ppg, 1),
                'point_differential': round(ppg - opp_ppg, 1)
            })
        
        return standings
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()