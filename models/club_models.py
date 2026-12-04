from dataclasses import dataclass, field


# =====================================================================
# PARTE DE ATLETAS DO ELENCO DO CLUBE
# =====================================================================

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


@dataclass
class Clube:
    nome: str
    ovr_medio: int
    elenco: list[AtletaElenco] = field(default_factory=list)

    def concorrencia_na_posicao(self, posicao: str) -> list[AtletaElenco]:
        pos_normalizada = (posicao or "").strip().upper()
        filtrados = [
            atleta
            for atleta in self.elenco
            if (atleta.posicao or "").strip().upper() == pos_normalizada
        ]
        return sorted(filtrados, key=lambda a: -(a.ovr or 0))

    def recalcular_ovr_medio(self) -> int:
        validos = [a.ovr for a in self.elenco if isinstance(a.ovr, int)]
        if not validos:
            return self.ovr_medio if isinstance(self.ovr_medio, int) else 70
        self.ovr_medio = round(sum(validos) / len(validos))
        return self.ovr_medio


@dataclass
@dataclass
class PartidaAgendada:
    adversario: str
    competicao: str
    data_str: str
    dia_semana: str
    em_casa: bool = True
    ovr_adversario: int = 72