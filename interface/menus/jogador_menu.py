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

    def _get_player_ovr(self, player: object) -> int:
        for attr_name in ("overall", "ovr"):
            val = getattr(player, attr_name, None)
            if isinstance(val, int):
                return val
        return 68

    def _format_attr_label(self, key: str) -> str:
        cleaned = str(key).replace("_", " ").strip()
        return cleaned.capitalize() if cleaned else "Atributo"

    def _get_bar_color(self, value: int) -> str:
        if value >= 75:
            return "#22c55e"
        if value >= 50:
            return "#38bdf8"
        return "#ef4444"

    def _show_submenu_list(self) -> None:
        self._clear()
        player = self.app.player
        if player is None:
            return

        ovr_val = self._get_player_ovr(player)
        role_text = getattr(player, "role", None) or "Sem função definida"

        tk.Label(
            self,
            text=f"{player.name}  •  {player.position}",
            font=("Segoe UI", 18, "bold"),
            fg="#f8fafc",
            bg="#12141a",
        ).pack()

        tk.Label(
            self,
            text=f"Função: {role_text}   |   OVR: {ovr_val}",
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
        if player is None:
            return

        tk.Label(
            self,
            text=submenu_name.upper(),
            font=("Segoe UI", 18, "bold"),
            fg="#38bdf8",
            bg="#12141a",
        ).pack(pady=(0, 12))

        if submenu_name == "Atributos":
            self._render_atributos(player)
        elif submenu_name == "Treinos":
            from interface.menus.player_training_view import PlayerTrainingView

            training_view = PlayerTrainingView(
                self,
                app=self.app,
                player=player,
                on_back=self._show_submenu_list,
            )
            training_view.pack(fill="both", expand=True)
        elif submenu_name == "Transferências":
            from interface.menus.player_transfers_view import PlayerTransfersView

            transfers_view = PlayerTransfersView(
                self,
                app=self.app,
                player=player,
                on_back=self._show_submenu_list,
            )
            transfers_view.pack(fill="both", expand=True)
        elif submenu_name == "Estatísticas":
            from interface.menus.player_stats_view import PlayerStatsView

            stats_view = PlayerStatsView(
                self,
                app=self.app,
                player=player,
                on_back=self._show_submenu_list,
            )
            stats_view.pack(fill="both", expand=True)
        elif submenu_name == "Prêmios Individuais":
            from interface.menus.player_awards_view import PlayerAwardsView

            awards_view = PlayerAwardsView(
                self,
                app=self.app,
                player=player,
                on_back=self._show_submenu_list,
            )
            awards_view.pack(fill="both", expand=True)
        else:
            tk.Label(
                self,
                text=f"Área de {submenu_name} em construção.",
                font=("Segoe UI", 11),
                fg="#cbd5e1",
                bg="#12141a",
            ).pack(pady=(12, 18))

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
        ).pack(pady=(14, 0))

    def _render_atributos(self, player: object) -> None:
        ovr_val = self._get_player_ovr(player)
        player_name = getattr(player, "name", "Jogador")
        player_pos = getattr(player, "position", "CA")
        player_role = getattr(player, "role", None) or "Função padrão"
        club_name = (
            getattr(player, "club", None)
            or getattr(getattr(self.app, "current_club", None), "nome", None)
            or "Sem clube"
        )

        # Topo: Card de OVR + Identidade do jogador
        header_card = tk.Frame(self, bg="#181c24", padx=14, pady=12)
        header_card.pack(fill="x", padx=28, pady=(0, 12))

        ovr_box = tk.Frame(header_card, bg="#0f172a", padx=14, pady=8)
        ovr_box.pack(side="left", padx=(0, 14))

        tk.Label(
            ovr_box,
            text=str(ovr_val),
            font=("Segoe UI", 20, "bold"),
            fg="#f8fafc",
            bg="#0f172a",
        ).pack()

        tk.Label(
            ovr_box,
            text="OVERALL",
            font=("Segoe UI", 7, "bold"),
            fg="#94a3b8",
            bg="#0f172a",
        ).pack()

        info_box = tk.Frame(header_card, bg="#181c24")
        info_box.pack(side="left", fill="both", expand=True)

        tk.Label(
            info_box,
            text=str(player_name).upper(),
            font=("Segoe UI", 14, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(anchor="w")

        tk.Label(
            info_box,
            text=f"{player_pos}  •  {player_role}",
            font=("Segoe UI", 9, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w", pady=(2, 2))

        tk.Label(
            info_box,
            text=f"Clube atual: {club_name}",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w")

        # Lista de atributos com barras
        attrs_card = tk.Frame(self, bg="#181c24", padx=16, pady=12)
        attrs_card.pack(fill="both", expand=True, padx=28)

        tk.Label(
            attrs_card,
            text="ATRIBUTOS",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 10))

        attributes = getattr(player, "attributes", None) or {}
        if not attributes:
            tk.Label(
                attrs_card,
                text="Nenhum atributo disponível.",
                font=("Segoe UI", 10),
                fg="#cbd5e1",
                bg="#181c24",
            ).pack(anchor="w")
            return

        for attr_key, raw_val in attributes.items():
            val = int(raw_val) if isinstance(raw_val, (int, float)) else 0
            clamped_val = max(0, min(100, val))
            ratio = clamped_val / 100.0
            bar_color = self._get_bar_color(clamped_val)
            label_text = self._format_attr_label(str(attr_key))

            row = tk.Frame(attrs_card, bg="#181c24")
            row.pack(fill="x", pady=5)
            row.grid_columnconfigure(0, weight=0)
            row.grid_columnconfigure(1, weight=1)
            row.grid_columnconfigure(2, weight=0)

            tk.Label(
                row,
                text=label_text,
                width=16,
                font=("Segoe UI", 10, "bold"),
                fg="#e2e8f0",
                bg="#181c24",
                anchor="w",
            ).grid(row=0, column=0, sticky="w", padx=(0, 10))

            bar_bg = tk.Frame(row, bg="#262d3d", height=8)
            bar_bg.grid(row=0, column=1, sticky="ew")
            bar_bg.grid_propagate(False)

            if ratio > 0:
                tk.Frame(bar_bg, bg=bar_color).place(
                    relx=0.0,
                    rely=0.0,
                    relwidth=ratio,
                    relheight=1.0,
                )

            tk.Label(
                row,
                text=str(val),
                width=4,
                font=("Segoe UI", 10, "bold"),
                fg="#f8fafc",
                bg="#181c24",
                anchor="e",
            ).grid(row=0, column=2, sticky="e", padx=(10, 0))