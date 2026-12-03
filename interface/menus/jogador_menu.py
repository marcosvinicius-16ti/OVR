import tkinter as tk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from interface.app_controller import AppController


class JogadorMenu(tk.Frame):
    SUBMENUS = (
        "Atributos",
        "Treinos",
        "Transferências",
        "Estatísticas",
        "Prêmios Individuais",
    )

    def __init__(self, parent: tk.Misc, app: "AppController") -> None:
        super().__init__(parent, bg="#12141a")
        self.app = app
        self._show_submenu_list()

    def _clear(self) -> None:
        for widget in self.winfo_children():
            widget.destroy()

    def _show_submenu_list(self) -> None:
        self._clear()
        player = self.app.player
        assert player is not None

        tk.Label(
            self,
            text=f"{player.name}  •  {player.position}",
            font=("Segoe UI", 18, "bold"),
            fg="#f8fafc",
            bg="#12141a",
        ).pack()

        tk.Label(
            self,
            text=f"Função: {player.role}   |   OVR: {player.overall}",
            font=("Segoe UI", 11, "bold"),
            fg="#38bdf8",
            bg="#12141a",
        ).pack(pady=(4, 18))

        buttons_box = tk.Frame(self, bg="#12141a")
        buttons_box.pack()

        for submenu_name in self.SUBMENUS:
            tk.Button(
                buttons_box,
                text=submenu_name,
                font=("Segoe UI", 11, "bold"),
                bg="#1e293b",
                fg="#f8fafc",
                activebackground="#334155",
                activeforeground="#ffffff",
                relief="flat",
                width=28,
                pady=9,
                cursor="hand2",
                command=lambda name=submenu_name: self._open_submenu(name),
            ).pack(pady=4)

    def _open_submenu(self, submenu_name: str) -> None:
        self._clear()
        player = self.app.player
        assert player is not None

        tk.Label(
            self,
            text=submenu_name.upper(),
            font=("Segoe UI", 18, "bold"),
            fg="#38bdf8",
            bg="#12141a",
        ).pack(pady=(0, 14))

        if submenu_name == "Atributos":
            box = tk.Frame(self, bg="#1e293b", padx=20, pady=14)
            box.pack(pady=(0, 18))
            for attr, val in player.attributes.items():
                tk.Label(
                    box,
                    text=f"{attr}: {val}",
                    font=("Consolas", 11, "bold"),
                    fg="#e2e8f0",
                    bg="#1e293b",
                ).pack(anchor="w", pady=2)
        else:
            tk.Label(
                self,
                text=f"Área de {submenu_name} em construção.",
                font=("Segoe UI", 11),
                fg="#cbd5e1",
                bg="#12141a",
            ).pack(pady=(0, 18))

        tk.Button(
            self,
            text="VOLTAR",
            font=("Segoe UI", 10, "bold"),
            bg="#334155",
            fg="#f8fafc",
            activebackground="#475569",
            activeforeground="#ffffff",
            relief="flat",
            width=18,
            pady=8,
            cursor="hand2",
            command=self._show_submenu_list,
        ).pack()