from dataclasses import dataclass
from datetime import date, datetime, timedelta
import re

from models.club_models import PartidaAgendada

WEEKDAYS_PT: tuple[str, ...] = (
    "Segunda-feira",
    "Terça-feira",
    "Quarta-feira",
    "Quinta-feira",
    "Sexta-feira",
    "Sábado",
    "Domingo",
)

_DATE_BR_PATTERN = re.compile(r"\b(\d{2}/\d{2}/\d{4})\b")


@dataclass
class DayAdvanceResult:
    new_date_str: str
    new_weekday: str
    match_today: PartidaAgendada | None
    remaining_matches: list[PartidaAgendada]


@dataclass
class AdvanceToMatchResult:
    new_date_str: str
    new_weekday: str
    match_today: PartidaAgendada | None
    remaining_matches: list[PartidaAgendada]
    days_advanced: int


def parse_date_br(date_str: str, fallback: date | None = None) -> date:
    if isinstance(date_str, str):
        match = _DATE_BR_PATTERN.search(date_str)
        if match:
            try:
                return datetime.strptime(match.group(1), "%d/%m/%Y").date()
            except ValueError:
                pass
    if fallback is not None:
        return fallback
    raise ValueError(f"Data inválida no calendário: {date_str!r}")


def format_date_br(d: date) -> str:
    return d.strftime("%d/%m/%Y")


def weekday_pt(d: date) -> str:
    return WEEKDAYS_PT[d.weekday()]


def advance_one_day(
    current_date_str: str,
    upcoming_matches: list[PartidaAgendada],
) -> DayAdvanceResult:
    current_date = parse_date_br(current_date_str)
    next_date = current_date + timedelta(days=1)
    next_date_str = format_date_br(next_date)
    next_weekday = weekday_pt(next_date)

    match_today: PartidaAgendada | None = None
    remaining: list[PartidaAgendada] = []

    for partida in upcoming_matches:
        try:
            partida_date = parse_date_br(partida.data_str)
        except ValueError:
            continue

        if partida_date < next_date:
            # Descarta partidas que já ficaram no passado
            continue
        if partida_date == next_date and match_today is None:
            match_today = partida
        else:
            remaining.append(partida)

    return DayAdvanceResult(
        new_date_str=next_date_str,
        new_weekday=next_weekday,
        match_today=match_today,
        remaining_matches=remaining,
    )


def advance_to_next_match(
    current_date_str: str,
    upcoming_matches: list[PartidaAgendada],
    max_days: int = 365,
) -> AdvanceToMatchResult:
    """Avança dia a dia até encontrar a próxima partida futura ou manter a data se não houver."""
    start_date = parse_date_br(current_date_str)
    cur_date_str = format_date_br(start_date)
    cur_weekday = weekday_pt(start_date)

    # Filtra apenas partidas estritamente futuras
    future_matches: list[PartidaAgendada] = []
    for partida in upcoming_matches:
        try:
            if parse_date_br(partida.data_str) > start_date:
                future_matches.append(partida)
        except ValueError:
            continue

    if not future_matches:
        return AdvanceToMatchResult(
            new_date_str=cur_date_str,
            new_weekday=cur_weekday,
            match_today=None,
            remaining_matches=[],
            days_advanced=0,
        )

    matches = future_matches
    days_advanced = 0
    while days_advanced < max_days and matches:
        step = advance_one_day(cur_date_str, matches)
        cur_date_str = step.new_date_str
        cur_weekday = step.new_weekday
        matches = step.remaining_matches
        days_advanced += 1

        if step.match_today is not None:
            return AdvanceToMatchResult(
                new_date_str=cur_date_str,
                new_weekday=cur_weekday,
                match_today=step.match_today,
                remaining_matches=matches,
                days_advanced=days_advanced,
            )

    return AdvanceToMatchResult(
        new_date_str=cur_date_str,
        new_weekday=cur_weekday,
        match_today=None,
        remaining_matches=matches,
        days_advanced=days_advanced,
    )