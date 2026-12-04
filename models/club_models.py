from dataclasses import dataclass, field


# =====================================================================
# PARTE DE ATLETAS DO ELENCO DO CLUBE
# =====================================================================
from dataclasses import dataclass, field


@dataclass
class ClubProposal:
    club_name: str
    division: str
    role: str
    offered_ovr: int = 70


@dataclass
class ClubProposal:
    name: str
    tier: str
    playtime_hint: str


def generate_initial_proposals() -> list[ClubProposal]:
    return [
        ClubProposal(
            name="Atlético Sul",
            tier="Fraco",
            playtime_hint="Boa chance de ganhar minutos logo no início e evoluir sem tanta pressão.",
        ),
        ClubProposal(
            name="Rival FC",
            tier="Forte",
            playtime_hint="Elenco mais forte e exigente: vaga disputada, mas salto rápido de visibilidade.",
        ),
    ]

@dataclass
class AtletaElenco:
    nome: str
    posicao: str
    ovr: int
    is_usuario: bool = False


# =====================================================================
# PARTE DO CLUBE E ELENCO
# =====================================================================
@dataclass
class Clube:
    nome: str
    ovr_medio: int
    elenco: list[AtletaElenco] = field(default_factory=list)

    def concorrencia_na_posicao(self, posicao: str) -> list[AtletaElenco]:
        filtrados = [atleta for atleta in self.elenco if atleta.posicao == posicao]
        return sorted(filtrados, key=lambda a: -a.ovr)


# =====================================================================
# PARTE DE PARTIDAS AGENDADAS (CALENDÁRIO)
# =====================================================================
@dataclass
class PartidaAgendada:
    adversario: str
    competicao: str
    data_str: str
    dia_semana: str
    em_casa: bool = True