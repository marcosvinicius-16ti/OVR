import tkinter as tk
from typing import TYPE_CHECKING

from interface.menus import EquipeMenu, InicioMenu, JogadorMenu
from interface.bottom_nav import BottomNavMenu

if TYPE_CHECKING:
    from interface.app_controller import AppController


class CareerScreen:
    def __init__(self, app: "AppController") -> None:
        self.app = app
        self.content_area: tk.Frame
        self.bottom_nav: BottomNavMenu

    def show(self) -> None:
        self.app.clear_window()
        assert self.app.player is not None

        self.content_area = tk.Frame(self.app.root, bg="#12141a", padx=24, pady=20)
        self.content_area.pack(fill="both", expand=True)

        self.bottom_nav = BottomNavMenu(
            self.app.root,
            on_tab_change=self._render_tab,
            initial_tab="INÍCIO",
        )
        self.bottom_nav.pack(side="bottom", fill="x")

        self._render_tab("INÍCIO")

    def _render_tab(self, tab_name: str) -> None:
        for widget in self.content_area.winfo_children():
            widget.destroy()

        menu_map: dict[str, type[tk.Frame]] = {
            "INÍCIO": InicioMenu,
            "JOGADOR": JogadorMenu,
            "EQUIPE": EquipeMenu,
        }

        menu_cls = menu_map.get(tab_name, InicioMenu)
        view = menu_cls(self.content_area, self.app)
        view.pack(fill="both", expand=True)

    def _render_tab(self, tab_name: str) -> None:
        self.app._ensure_career_state()
        for widget in self.content_area.winfo_children():
            widget.destroy()

        menu_map: dict[str, type[tk.Frame]] = {
            "INÍCIO": InicioMenu,
            "JOGADOR": JogadorMenu,
            "EQUIPE": EquipeMenu,
        }

        menu_cls = menu_map.get(tab_name, InicioMenu)
        view = menu_cls(self.content_area, self.app)
        view.pack(fill="both", expand=True)