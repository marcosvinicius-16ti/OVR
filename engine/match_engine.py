from dataclasses import dataclass
import random

from models.club_models import PartidaAgendada


@dataclass
class MatchResult:
    date_str: str
    competition: str
    home_team: str
    away_team: str
    home_goals: int
    away_goals: int
    player_minutes: int
    player_goals: int
    player_assists: int
    player_rating: float


def _get_player_ovr(player: object) -> int:
    for attr in ("overall", "ovr"):
        val = getattr(player, attr, None)
        if isinstance(val, int):
            return max(40, min(99, val))
    return 68


def _get_player_position(player: object) -> str:
    pos = getattr(player, "position", "") or ""
    return str(pos).strip().upper()


def _get_player_club_display_name(app: object, player: object) -> str:
    club = getattr(player, "club", None) or getattr(app, "current_club", None)
    if isinstance(club, str) and club.strip():
        return club.strip()
    if club is not None:
        for attr in ("nome", "name"):
            val = getattr(club, attr, None)
            if isinstance(val, str) and val.strip():
                return val.strip()
    return "Meu Clube"


def simulate_match(
    partida: PartidaAgendada,
    player: object,
    app: object | None = None,
    rng: random.Random | None = None,
) -> MatchResult:
    rng = rng or random.Random()
    ovr = _get_player_ovr(player)
    pos = _get_player_position(player)

    player_club = _get_player_club_display_name(app, player)
    opponent_name = str(getattr(partida, "adversario", None) or "Adversário")
    competition = str(getattr(partida, "competicao", None) or "Partida")
    date_str = str(getattr(partida, "data_str", None) or "")
    em_casa = bool(getattr(partida, "em_casa", True))
    opp_ovr = int(getattr(partida, "ovr_adversario", 72) or 72)

    if em_casa:
        home_team = player_club
        away_team = opponent_name
        player_team_ovr = ovr
        opp_team_ovr = opp_ovr
    else:
        home_team = opponent_name
        away_team = player_club
        opp_team_ovr = ovr
        player_team_ovr = opp_ovr

    # Minutos jogados
    starter_roll = rng.random()
    if starter_roll < 0.72:
        player_minutes = rng.choice([70, 75, 80, 85, 90, 90])
    elif starter_roll < 0.92:
        player_minutes = rng.choice([20, 25, 30, 35, 45])
    else:
        player_minutes = 0

    minute_factor = player_minutes / 90.0
    is_attacker = pos in ("ATA", "CA", "PE", "PD", "LW", "RW", "ST", "CF")
    is_midfielder = pos in ("MEI", "MC", "VOL", "CAM", "CM", "CDM", "ME", "MD")

    goal_prob = minute_factor * (0.12 + max(0.0, (ovr - 65) * 0.008))
    assist_prob = minute_factor * (0.10 + max(0.0, (ovr - 65) * 0.007))

    if is_attacker:
        goal_prob *= 1.45
        assist_prob *= 1.05
    elif is_midfielder:
        goal_prob *= 0.85
        assist_prob *= 1.35
    else:
        goal_prob *= 0.30
        assist_prob *= 0.55

    player_goals = 0
    player_assists = 0
    if player_minutes > 0:
        if rng.random() < min(0.85, goal_prob):
            player_goals = 1 + (1 if rng.random() < 0.15 * (ovr / 80.0) else 0)
        if rng.random() < min(0.80, assist_prob):
            player_assists = 1

    # Médias de gols considerando mando de campo e diferença de força (OVR)
    diff_factor = (player_team_ovr - opp_team_ovr) / 30.0
    home_advantage = 0.25 if em_casa else -0.15
    player_side_mean = max(0.3, 1.35 + home_advantage + diff_factor * 0.45)
    other_side_mean = max(0.3, 1.25 - home_advantage - diff_factor * 0.35)

    if em_casa:
        home_goals = max(0, int(rng.gauss(player_side_mean, 1.1)))
        away_goals = max(0, int(rng.gauss(other_side_mean, 1.0)))
    else:
        away_goals = max(0, int(rng.gauss(player_side_mean, 1.1)))
        home_goals = max(0, int(rng.gauss(other_side_mean, 1.0)))

    # Garante consistência entre gols/assistências do jogador e gols do clube dele
    needed_team_goals = player_goals + (1 if player_assists > 0 else 0)
    if em_casa:
        if home_goals < needed_team_goals:
            home_goals = needed_team_goals
    else:
        if away_goals < needed_team_goals:
            away_goals = needed_team_goals

    # Nota da partida
    base_rating = 6.2 + (ovr - 70) * 0.025 + minute_factor * 0.3
    base_rating += player_goals * 0.85 + player_assists * 0.55

    player_side_goals = home_goals if em_casa else away_goals
    opp_side_goals = away_goals if em_casa else home_goals
    if player_side_goals > opp_side_goals:
        base_rating += 0.25
    elif player_side_goals < opp_side_goals:
        base_rating -= 0.15

    rating = round(max(5.0, min(9.8, base_rating + rng.uniform(-0.35, 0.35))), 1)

    return MatchResult(
        date_str=date_str,
        competition=competition,
        home_team=home_team,
        away_team=away_team,
        home_goals=home_goals,
        away_goals=away_goals,
        player_minutes=player_minutes,
        player_goals=player_goals,
        player_assists=player_assists,
        player_rating=rating,
    )


def record_match_result(target_store: object, player: object, result: MatchResult) -> None:
    history = getattr(target_store, "match_history", None)
    if not isinstance(history, list):
        history = []
        setattr(target_store, "match_history", history)
    history.append(result)

    stats = getattr(player, "career_stats", None)
    if not isinstance(stats, dict):
        stats = {"games": 0, "minutes": 0, "goals": 0, "assists": 0, "ratings": []}
        setattr(player, "career_stats", stats)

    if result.player_minutes > 0:
        stats["games"] = int(stats.get("games", 0)) + 1
    stats["minutes"] = int(stats.get("minutes", 0)) + result.player_minutes
    stats["goals"] = int(stats.get("goals", 0)) + result.player_goals
    stats["assists"] = int(stats.get("assists", 0)) + result.player_assists

    ratings = stats.get("ratings")
    if not isinstance(ratings, list):
        ratings = []
        stats["ratings"] = ratings
    if result.player_minutes > 0:
        ratings.append(result.player_rating)