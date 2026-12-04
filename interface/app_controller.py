import tkinter as tk

from interface.career_screen import CareerScreen
from interface.creation_screens import CreationScreens
from interface.proposals_screen import ProposalsScreens
from models import (
    AtletaElenco,
    Clube,
    ClubProposal,
    PartidaAgendada,
    Player,
    generate_base_attributes,
    generate_initial_proposals,
)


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
            AtletaElenco(self.player.name, self.player.position, user_ovr, is_usuario=True),
        ]

        avg_ovr = round(sum(a.ovr for a in base_squad) / len(base_squad))
        self.current_club = Clube(
            nome=self.player.club,
            ovr_medio=avg_ovr,
            elenco=base_squad,
        )

        self.upcoming_matches = [
            PartidaAgendada("Atlético Sul", "Campeonato Nacional", "04/02/2026", "Quarta-feira", em_casa=True),
            PartidaAgendada("Real Norte", "Campeonato Nacional", "08/02/2026", "Domingo", em_casa=False),
            PartidaAgendada("Rival FC", "Copa Nacional", "11/02/2026", "Quarta-feira", em_casa=True),
        ]