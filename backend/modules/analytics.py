"""
Analitika modulları - Trend analizi və məlumat işləniş
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TrendAnalytics:
    """Trend analizi sinifi"""
    
    @staticmethod
    def calculate_moving_average(data: pd.Series, window: int = 5) -> pd.Series:
        """Hərəkətli orta hesabla"""
        try:
            return data.rolling(window=window, min_periods=1).mean()
        except Exception as e:
            logger.error(f"Hərəkətli orta hesablamakda xəta: {e}")
            return data
    
    @staticmethod
    def calculate_trend(data: pd.Series) -> Dict:
        """Trendin istiqamətini müəyyən et"""
        try:
            if len(data) < 2:
                return {'trend': 'neutral', 'change_percent': 0}
            
            first_val = data.iloc[0]
            last_val = data.iloc[-1]
            change_percent = ((last_val - first_val) / first_val) * 100 if first_val != 0 else 0
            
            if change_percent > 5:
                trend = 'up'
            elif change_percent < -5:
                trend = 'down'
            else:
                trend = 'neutral'
            
            return {
                'trend': trend,
                'change_percent': round(change_percent, 2),
                'start_value': first_val,
                'end_value': last_val
            }
        except Exception as e:
            logger.error(f"Trend müəyyənləşdirmədə xəta: {e}")
            return {'trend': 'unknown', 'change_percent': 0}
    
    @staticmethod
    def calculate_volatility(data: pd.Series) -> float:
        """Məlumatların volatilliyi (dəyişkənliyi)"""
        try:
            return round(data.std(), 2)
        except Exception as e:
            logger.error(f"Volatillik hesablamakda xəta: {e}")
            return 0.0
    
    @staticmethod
    def identify_peaks_and_troughs(data: pd.Series, window: int = 3) -> Dict:
        """Yüksək və aşağı nöqtələri tap"""
        try:
            peaks = []
            troughs = []
            
            for i in range(window, len(data) - window):
                window_data = data.iloc[i-window:i+window+1]
                if data.iloc[i] == window_data.max():
                    peaks.append({'index': i, 'value': data.iloc[i]})
                if data.iloc[i] == window_data.min():
                    troughs.append({'index': i, 'value': data.iloc[i]})
            
            return {
                'peaks': peaks,
                'troughs': troughs,
                'recent_peak': peaks[-1] if peaks else None,
                'recent_trough': troughs[-1] if troughs else None
            }
        except Exception as e:
            logger.error(f"Yüksək/aşağı nöqtə tapışda xəta: {e}")
            return {'peaks': [], 'troughs': []}


class ComparativeStatistics:
    """Müqayisəli statistika"""
    
    @staticmethod
    def compare_teams(team1_stats: Dict, team2_stats: Dict) -> Dict:
        """İki komandanı müqayisə et"""
        try:
            comparison = {}
            
            for key in team1_stats.keys():
                if key in team2_stats and isinstance(team1_stats[key], (int, float)):
                    team1_val = team1_stats[key]
                    team2_val = team2_stats[key]
                    
                    if team1_val > team2_val:
                        winner = team1_stats.get('name', 'Team 1')
                        difference = team1_val - team2_val
                        percentage = (difference / team2_val * 100) if team2_val != 0 else 0
                    elif team2_val > team1_val:
                        winner = team2_stats.get('name', 'Team 2')
                        difference = team2_val - team1_val
                        percentage = (difference / team1_val * 100) if team1_val != 0 else 0
                    else:
                        winner = 'Bərabər'
                        difference = 0
                        percentage = 0
                    
                    comparison[key] = {
                        'team1': team1_val,
                        'team2': team2_val,
                        'winner': winner,
                        'difference': round(difference, 2),
                        'percentage_diff': round(percentage, 2)
                    }
            
            return comparison
        except Exception as e:
            logger.error(f"Komanda müqayisəsində xəta: {e}")
            return {}
    
    @staticmethod
    def calculate_percentile_rank(value: float, data: List[float]) -> float:
        """Persentil dərəcəsini hesabla"""
        try:
            data_sorted = sorted(data)
            rank = (sum(1 for x in data_sorted if x <= value)) / len(data_sorted) * 100
            return round(rank, 2)
        except Exception as e:
            logger.error(f"Persentil dərəcə hesablamakda xəta: {e}")
            return 0.0
    
    @staticmethod
    def performance_score(stats: Dict, weights: Optional[Dict] = None) -> float:
        """Performans balı hesabla"""
        try:
            if not weights:
                weights = {key: 1 for key in stats.keys() if isinstance(stats[key], (int, float))}
            
            total_weight = sum(weights.values())
            if total_weight == 0:
                return 0.0
            
            score = 0
            for key, weight in weights.items():
                if key in stats and isinstance(stats[key], (int, float)):
                    score += stats[key] * weight
            
            return round(score / total_weight, 2)
        except Exception as e:
            logger.error(f"Performans balı hesablamakda xəta: {e}")
            return 0.0


class SeasonAnalytics:
    """Mövsüm analitikası"""
    
    @staticmethod
    def calculate_form(results: List[str], window: int = 5) -> str:
        """Komandanın son forma durumunu müəyyən et"""
        try:
            # W = Qələbə, D = Bərabər, L = Məğlubiyyət
            if len(results) < window:
                window = len(results)
            
            recent = results[-window:]
            wins = recent.count('W')
            draws = recent.count('D')
            losses = recent.count('L')
            
            if wins >= 3:
                return 'Çox yaxşı'
            elif wins >= 2:
                return 'Yaxşı'
            elif draws >= 2 or (wins == 1 and draws == 1):
                return 'Orta'
            elif losses >= 2:
                return 'Pis'
            else:
                return 'Zəif'
        except Exception as e:
            logger.error(f"Forma hesablamakda xəta: {e}")
            return 'Bilinmir'
    
    @staticmethod
    def calculate_win_rate(results: List[str]) -> float:
        """Qələbə faizini hesabla"""
        try:
            if not results:
                return 0.0
            win_rate = results.count('W') / len(results) * 100
            return round(win_rate, 2)
        except Exception as e:
            logger.error(f"Qələbə faizi hesablamakda xəta: {e}")
            return 0.0
    
    @staticmethod
    def home_vs_away_analysis(home_stats: Dict, away_stats: Dict) -> Dict:
        """Ev və depo oyunu statistikası"""
        try:
            analysis = {
                'home_advantage': home_stats.get('avg_goals', 0) - away_stats.get('avg_goals', 0),
                'home_win_rate': home_stats.get('win_rate', 0),
                'away_win_rate': away_stats.get('win_rate', 0),
                'home_draws': home_stats.get('draws', 0),
                'away_draws': away_stats.get('draws', 0),
            }
            return analysis
        except Exception as e:
            logger.error(f"Ev/depo analizi xətası: {e}")
            return {}


class StatisticalModels:
    """Statistik modellər"""
    
    @staticmethod
    def correlation_analysis(data1: pd.Series, data2: pd.Series) -> float:
        """İki məlumat sırası arasında korrelyasiya"""
        try:
            return round(data1.corr(data2), 3)
        except Exception as e:
            logger.error(f"Korrelyasiya hesablamakda xəta: {e}")
            return 0.0
    
    @staticmethod
    def linear_regression_forecast(data: pd.Series, periods: int = 3) -> List[float]:
        """Xətti reqressiya ilə proqnoz"""
        try:
            x = np.arange(len(data)).reshape(-1, 1)
            y = data.values
            
            # Sadə xətti reqressiya
            A = np.vstack([x.flatten(), np.ones(len(x))]).T
            m, c = np.linalg.lstsq(A, y, rcond=None)[0]
            
            # Gələcək dəyərləri proqnozla
            future_x = np.arange(len(data), len(data) + periods)
            forecast = m * future_x + c
            
            return [round(f, 2) for f in forecast]
        except Exception as e:
            logger.error(f"Proqnoz hesablamakda xəta: {e}")
            return []
