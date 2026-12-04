from dataclasses import dataclass, field


# =====================================================================
# PARTE DE ATLETAS DO ELENCO
# =====================================================================
@dataclass
class AtletaElenco:
    nome: str
    posicao: str
    ovr: int
    is_usuario: bool = False


# =====================================================================
# PARTE DO JOGADOR CONTROLADO PELO USUÁRIO
# =====================================================================
@dataclass
class JogadorUsuario:
    nome: str
    posicao: str
    ovr: int
    condicao_fisica: int = 100
    ultimas_notas: list[float] = field(default_factory=list)
    jogos: int = 0
    gols: int = 0
    assistencias: int = 0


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
# PARTE DE PARTIDAS AGENDADAS
# =====================================================================
@dataclass
@dataclass
class PartidaAgendada:
    adversario: str
    competicao: str
    data_str: str
    dia_semana: str
    em_casa: bool = True
    ovr_adversario: int = 70  # <-- Adicionar aqui