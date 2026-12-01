import random
from dataclasses import dataclass


@dataclass(frozen=True)
class ClubProposal:
    name: str
    tier: str  # "Forte" ou "Fraco"
    playtime_hint: str


WEAK_CLUBS: tuple[ClubProposal, ...] = (
    ClubProposal(
        name="Coxa do Sul",
        tier="Fraco",
        playtime_hint="Mais chances de ser titular / Mais tempo de jogo",
    ),
    ClubProposal(
        name="Leão da Barra",
        tier="Fraco",
        playtime_hint="Mais chances de ser titular / Mais tempo de jogo",
    ),
)

STRONG_CLUBS: tuple[ClubProposal, ...] = (
    ClubProposal(
        name="Celeste Belo",
        tier="Forte",
        playtime_hint="Elenco mais forte / Menos tempo de jogo",
    ),
    ClubProposal(
        name="Galo das Gerais",
        tier="Forte",
        playtime_hint="Elenco mais forte / Menos tempo de jogo",
    ),
)


def generate_initial_proposals() -> list[ClubProposal]:
    weak_choice = random.choice(WEAK_CLUBS)
    strong_choice = random.choice(STRONG_CLUBS)
    proposals = [weak_choice, strong_choice]
    random.shuffle(proposals)
    return proposals