import tkinter as tk

from interface.career_screen import CareerScreen
from interface.creation_screens import CreationScreens
from interface.proposals_screen import ProposalsScreens
from models.calendar_engine import (
    advance_one_day as engine_advance_one_day,
    advance_to_next_match as engine_advance_to_next_match,
)
from models import (
    AtletaElenco,
    Clube,
    ClubProposal,
    PartidaAgendada,
    Player,
    generate_base_attributes,
    generate_initial_proposals,
)
from models.calendar_engine import advance_one_day


class AppController:
    INITIAL_POINTS = 10

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("OVR Simulator")
        self.root.geometry("760x560")
        self.root.resizable(False, False)
        self.root.configure(bg="#12141a")

        self.player_name: str = ""
        self.player_position: str = "CA"
        self.base_attributes: dict[str, int] = {}
        self.current_attributes: dict[str, int] = {}
        self.remaining_points: int = self.INITIAL_POINTS
        self.player: Player | None = None
        self.current_proposals: list[ClubProposal] = []
        self.match_today: PartidaAgendada | None = None

        # =====================================================================
        # PARTE DO ESTADO DA CARREIRA (CLUBE, DATA E PRÓXIMOS JOGOS)
        # =====================================================================
        self.current_club: Clube | None = None
        self.current_date_str: str = "01/02/2026"
        self.current_weekday: str = "Domingo"
        self.upcoming_matches: list[PartidaAgendada] = []

        self.creation = CreationScreens(self)
        self.proposals = ProposalsScreens(self)
        self.career = CareerScreen(self)

        self.show_welcome_screen()

    def clear_window(self) -> None:
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_welcome_screen(self) -> None:
        self.creation.show_welcome()

    def prepare_attributes(self, name: str, position: str) -> None:
        self.player_name = name
        self.player_position = position
        self.base_attributes = generate_base_attributes(position)
        self.current_attributes = dict(self.base_attributes)
        self.remaining_points = self.INITIAL_POINTS

    def finalize_player_creation(self) -> None:
        self.player = Player(
            name=self.player_name,
            position=self.player_position,
            attributes=dict(self.current_attributes),
        )
        self.current_proposals = generate_initial_proposals()

    def show_game_screen(self) -> None:
        assert self.player is not None
        if not self.player.club:
            self.proposals.show_pre_career()
        else:
            self._ensure_career_state()
            self.career.show()

    # -------------------------------------------------------------------------
    # INICIALIZAÇÃO DO ESTADO DA CARREIRA APÓS ASSINAR COM UM CLUBE
    # -------------------------------------------------------------------------
    def _ensure_career_state(self) -> None:
        assert self.player is not None
        if self.current_club is not None:
            return

        user_ovr = getattr(self.player, "ovr", 68)
        base_squad = [
            AtletaElenco("Rafael Costa", "GL", 74),
            AtletaElenco("Bruno Teles", "GL", 69),
            AtletaElenco("Igor Mendes", "ZAG", 75),
            AtletaElenco("Caio Rocha", "ZAG", 73),
            AtletaElenco("Thiago Lins", "ZAG", 70),
            AtletaElenco("Lucas Prado", "LD", 72),
            AtletaElenco("Diego Nunes", "LE", 71),
            AtletaElenco("Mateus Pires", "VOL", 74),
            AtletaElenco("André Souza", "VOL", 70),
            AtletaElenco("Henrique Dias", "MC", 75),
            AtletaElenco("Gabriel Lima", "MC", 72),
            AtletaElenco("Vitor Alves", "MAT", 76),
            AtletaElenco("João Pedro", "PD", 73),
            AtletaElenco("Arthur Melo", "PE", 74),
            AtletaElenco("Pedro Henrique", "CA", 75),
            AtletaElenco("Davi Luiz", "CA", 71),
            AtletaElenco(
                self.player.name, self.player.position, user_ovr, is_usuario=True
            ),
        ]

        avg_ovr = round(sum(a.ovr for a in base_squad) / len(base_squad))
        self.current_club = Clube(
            nome=self.player.club,
            ovr_medio=avg_ovr,
            elenco=base_squad,
        )

        self.upcoming_matches = [
            PartidaAgendada(
                "Atlético Sul",
                "Campeonato Nacional",
                "04/02/2026",
                "Quarta-feira",
                em_casa=True,
            ),
            PartidaAgendada(
                "Real Norte",
                "Campeonato Nacional",
                "08/02/2026",
                "Domingo",
                em_casa=False,
            ),
            PartidaAgendada(
                "Rival FC", "Copa Nacional", "11/02/2026", "Quarta-feira", em_casa=True
            ),
        ]

    def _get_player_ovr(self) -> int:
        assert self.player is not None
        for attr_name in ("overall", "ovr"):
            val = getattr(self.player, attr_name, None)
            if isinstance(val, int) and val > 0:
                return val
        return 68

    def _build_default_squad(self, player_ovr: int) -> list[AtletaElenco]:
        assert self.player is not None
        p_name = (self.player.name or "Jogador").strip() or "Jogador"
        p_pos = (self.player.position or "CA").strip().upper() or "CA"

        squad = [
            AtletaElenco("Rafael Costa", "GL", 74),
            AtletaElenco("Bruno Teles", "GL", 69),
            AtletaElenco("Igor Mendes", "ZAG", 75),
            AtletaElenco("Caio Rocha", "ZAG", 73),
            AtletaElenco("Thiago Lins", "ZAG", 70),
            AtletaElenco("Lucas Prado", "LD", 72),
            AtletaElenco("Diego Nunes", "LE", 71),
            AtletaElenco("Mateus Pires", "VOL", 74),
            AtletaElenco("André Souza", "VOL", 70),
            AtletaElenco("Henrique Dias", "MC", 75),
            AtletaElenco("Gabriel Lima", "MC", 72),
            AtletaElenco("Vitor Alves", "MAT", 76),
            AtletaElenco("João Pedro", "PD", 73),
            AtletaElenco("Arthur Melo", "PE", 74),
            AtletaElenco("Pedro Henrique", "CA", 75),
            AtletaElenco("Davi Luiz", "CA", 71),
            AtletaElenco(p_name, p_pos, player_ovr, is_usuario=True),
        ]
        return squad

    def _build_default_matches(self, club_name: str) -> list[PartidaAgendada]:
        rival_inicial = "Real Norte" if club_name != "Real Norte" else "Atlético Sul"
        return [
            PartidaAgendada(
                rival_inicial,
                "Campeonato Nacional",
                "04/02/2026",
                "Quarta-feira",
                em_casa=True,
            ),
            PartidaAgendada(
                "Atlético Sul" if club_name != "Atlético Sul" else "Rival FC",
                "Campeonato Nacional",
                "08/02/2026",
                "Domingo",
                em_casa=False,
            ),
            PartidaAgendada(
                "Rival FC" if club_name != "Rival FC" else "Real Norte",
                "Copa Nacional",
                "11/02/2026",
                "Quarta-feira",
                em_casa=True,
            ),
        ]

    def _ensure_career_state(self) -> None:
        assert self.player is not None
        club_name = (self.player.club or "").strip()
        if not club_name:
            club_name = "Clube Sem Nome"
            self.player.club = club_name

        player_ovr = self._get_player_ovr()

        club_mismatch = (
            self.current_club is None
            or (self.current_club.nome or "").strip() != club_name
            or not isinstance(self.current_club.elenco, list)
            or len(self.current_club.elenco) == 0
        )

        if club_mismatch:
            squad = self._build_default_squad(player_ovr)
            avg_ovr = round(sum(a.ovr for a in squad) / len(squad))
            self.current_club = Clube(
                nome=club_name,
                ovr_medio=avg_ovr,
                elenco=squad,
            )
        else:
            assert self.current_club is not None
            # Garante que o atleta do usuário exista e reflita o OVR atual
            usuario_presente = False
            for atleta in self.current_club.elenco:
                if getattr(atleta, "is_usuario", False):
                    atleta.nome = self.player.name or atleta.nome
                    atleta.posicao = self.player.position or atleta.posicao
                    atleta.ovr = player_ovr
                    usuario_presente = True
                    break
            if not usuario_presente:
                self.current_club.elenco.append(
                    AtletaElenco(
                        self.player.name or "Jogador",
                        self.player.position or "CA",
                        player_ovr,
                        is_usuario=True,
                    )
                )
            self.current_club.recalcular_ovr_medio()

        if not self.current_date_str:
            self.current_date_str = "01/02/2026"
        if not self.current_weekday:
            self.current_weekday = "Domingo"

        if (
            not isinstance(self.upcoming_matches, list)
            or len(self.upcoming_matches) == 0
        ):
            self.upcoming_matches = self._build_default_matches(club_name)
    
    def advance_day(self) -> None:
        self._ensure_career_state()
        result = advance_one_day(self.current_date_str, self.upcoming_matches)

        self.current_date_str = result.new_date_str
        self.current_weekday = result.new_weekday
        self.upcoming_matches = result.remaining_matches

        if result.match_today is not None:
        # Aqui entra o gancho da partida do dia (ex.: abrir tela/modal de jogo ou simular)
            self.pending_match = result.match_today

        self.show_game_screen()

    def advance_to_next_match(self) -> None:
        self._ensure_career_state()

        if self.match_today is not None:
            return

        result = engine_advance_to_next_match(
            self.current_date_str,
            self.upcoming_matches,
    )
        self.current_date_str = result.new_date_str
        self.current_weekday = result.new_weekday
        self.upcoming_matches = result.remaining_matches
        self.match_today = result.match_today
        self.show_game_screen()

    def go_to_match(self) -> None:
        """Gancho para abrir o submenu / tela da partida do dia."""
        if self.match_today is None:
            return
        # Futuro: abrir tela/submenu detalhado da partida usando self.match_today
        self.match_today = None
        self.show_game_screen()
    