import tkinter as tk

from interface.career_screen import CareerScreen
from interface.creation_screens import CreationScreens
from interface.proposals_screen import ProposalsScreens
from models import (
    ClubProposal,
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
            self.career.show()