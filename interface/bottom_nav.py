import tkinter as tk
from typing import Callable


class BottomNavMenu(tk.Frame):
    TABS = ("INÍCIO", "JOGADOR", "EQUIPE")

    def __init__(
        self,
        parent: tk.Misc,
        on_tab_change: Callable[[str], None],
        initial_tab: str = "INÍCIO",
    ) -> None:
        super().__init__(parent, bg="#0f172a")
        self.on_tab_change = on_tab_change
        self.active_tab = initial_tab
        self.buttons: dict[str, tk.Button] = {}

        for idx, tab_name in enumerate(self.TABS):
            self.grid_columnconfigure(idx, weight=1)

            btn = tk.Button(
                self,
                text=tab_name,
                font=("Segoe UI", 11, "bold"),
                relief="flat",
                bd=0,
                pady=14,
                cursor="hand2",
                command=lambda name=tab_name: self.select_tab(name),
            )
            btn.grid(row=0, column=idx, sticky="nsew")
            self.buttons[tab_name] = btn

        self._refresh_styles()

    def select_tab(self, tab_name: str) -> None:
        if tab_name == self.active_tab:
            return
        self.active_tab = tab_name
        self._refresh_styles()
        self.on_tab_change(tab_name)

    def _refresh_styles(self) -> None:
        for tab_name, btn in self.buttons.items():
            if tab_name == self.active_tab:
                btn.config(
                    bg="#f8fafc",
                    fg="#0f172a",
                    activebackground="#f8fafc",
                    activeforeground="#0f172a",
                )
            else:
                btn.config(
                    bg="#0f172a",
                    fg="#f8fafc",
                    activebackground="#1e293b",
                    activeforeground="#f8fafc",
                )