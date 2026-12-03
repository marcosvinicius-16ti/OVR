import tkinter as tk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from interface.app_controller import AppController


class EquipeMenu(tk.Frame):
    def __init__(self, parent: tk.Misc, app: "AppController") -> None:
        super().__init__(parent, bg="#12141a")
        self.app = app
        self._build_ui()

    def _build_ui(self) -> None:
        player = self.app.player
        assert player is not None

        tk.Label(
            self,
            text="EQUIPE",
            font=("Segoe UI", 20, "bold"),
            fg="#38bdf8",
            bg="#12141a",
        ).pack(pady=(0, 12))

        tk.Label(
            self,
            text=f"Clube atual: {player.club}",
            font=("Segoe UI", 13, "bold"),
            fg="#f8fafc",
            bg="#12141a",
        ).pack(pady=(0, 6))

        tk.Label(
            self,
            text="Informações do elenco e clube em breve.",
            font=("Segoe UI", 10),
            fg="#94a3b8",
            bg="#12141a",
        ).pack()