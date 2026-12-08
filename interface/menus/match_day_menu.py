import tkinter as tk
from typing import TYPE_CHECKING

from randons.clima import sortear_clima

if TYPE_CHECKING:
    from interface.app_controller import AppController


class MatchDayMenu(tk.Frame):
    def __init__(self, parent: tk.Misc, app: "AppController") -> None:
        super().__init__(parent, bg="#12141a")
        self.app = app
        self.clima_atual = sortear_clima()

        self._build_header()
        self._build_player_status_card()
        self._build_formation_preview()
        self._build_actions()

    def _get_player_ovr(self) -> int:
        player = self.app.player
        if player is None:
            return 68
        for attr in ("overall", "ovr"):
            val = getattr(player, attr, None)
            if isinstance(val, int) and val > 0:
                return val
        return 68

    def _is_starter(self) -> bool:
        """Define um critério inicial simples de titular vs. reserva com base no elenco."""
        club = self.app.current_club
        player_ovr = self._get_player_ovr()
        if club is None or not getattr(club, "elenco", None):
            return player_ovr >= 72

        user_pos = ((self.app.player.position if self.app.player else "") or "").strip().upper()
        same_pos_others = [
            getattr(a, "ovr", 70)
            for a in club.elenco
            if not getattr(a, "is_usuario", False)
            and str(getattr(a, "posicao", "")).strip().upper() == user_pos
        ]
        if not same_pos_others:
            return True
        return player_ovr >= max(same_pos_others)

    def _build_header(self) -> None:
        match = self.app.match_today
        club = self.app.current_club
        club_name = club.nome if club is not None else "Meu Clube"
        club_ovr = club.ovr_medio if club is not None else 70

        opp_name = getattr(match, "adversario", "Adversário")
        opp_ovr = getattr(match, "ovr_adversario", 72)
        comp = getattr(match, "competicao", "Partida")
        em_casa = bool(getattr(match, "em_casa", True))
        mando_txt = "Mandante" if em_casa else "Visitante"

        top = tk.Frame(self, bg="#181c24", padx=14, pady=10)
        top.pack(fill="x", pady=(0, 8))

        row1 = tk.Frame(top, bg="#181c24")
        row1.pack(fill="x")

        tk.Label(
            row1,
            text=f"DIA DE JOGO  •  {str(comp).upper()}  •  {mando_txt}",
            font=("Segoe UI", 8, "bold"),
            fg="#22c55e",
            bg="#181c24",
        ).pack(side="left")

        tk.Label(
            row1,
            text=f"Clima: {self.clima_atual}",
            font=("Segoe UI", 8),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(side="right")

        tk.Label(
            top,
            text=f"{club_name} ({club_ovr})  vs  {opp_name} ({opp_ovr})",
            font=("Segoe UI", 14, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(anchor="w", pady=(3, 1))

        tk.Label(
            top,
            text=f"{self.app.current_weekday}, {self.app.current_date_str}",
            font=("Segoe UI", 9),
            fg="#cbd5e1",
            bg="#181c24",
        ).pack(anchor="w")

    def _build_player_status_card(self) -> None:
        player = self.app.player
        p_name = (player.name if player and player.name else "Jogador")
        p_pos = ((player.position if player and player.position else "CA") or "CA").upper()
        p_ovr = self._get_player_ovr()
        starter = self._is_starter()

        badge_text = "TITULAR" if starter else "RESERVA"
        badge_bg = "#14532d" if starter else "#451a03"
        badge_fg = "#4ade80" if starter else "#fbbf24"
        note_text = (
            "Você começa entre os 11 iniciais."
            if starter
            else "Você começa no banco e pode entrar durante a partida."
        )

        card = tk.Frame(self, bg="#1e293b", padx=14, pady=10)
        card.pack(fill="x", pady=(0, 8))

        top_line = tk.Frame(card, bg="#1e293b")
        top_line.pack(fill="x")

        tk.Label(
            top_line,
            text=f"{p_name}  •  {p_pos}",
            font=("Segoe UI", 11, "bold"),
            fg="#f8fafc",
            bg="#1e293b",
        ).pack(side="left")

        tk.Label(
            top_line,
            text=badge_text,
            font=("Segoe UI", 8, "bold"),
            fg=badge_fg,
            bg=badge_bg,
            padx=8,
            pady=2,
        ).pack(side="right")

        tk.Label(
            card,
            text=f"OVR: {p_ovr}   |   {note_text}",
            font=("Segoe UI", 9),
            fg="#cbd5e1",
            bg="#1e293b",
        ).pack(anchor="w", pady=(4, 0))

    def _split_starters_and_bench(self) -> tuple[list[tuple[str, int, bool]], list[tuple[str, int, bool]]]:
        """Retorna (titulares, reservas) como tuplas (nome_ou_pos, ovr, is_usuario)."""
        club = self.app.current_club
        player = self.app.player
        p_name = (player.name if player and player.name else "Jogador").strip() or "Jogador"
        p_pos = ((player.position if player and player.position else "CA") or "CA").strip().upper()
        p_ovr = self._get_player_ovr()
        starter = self._is_starter()

        if not club or not getattr(club, "elenco", None):
            default_starters = [
                ("GL", 74, False),
                ("LE", 71, False),
                ("ZAG", 75, False),
                ("ZAG", 73, False),
                ("LD", 72, False),
                ("VOL", 74, False),
                ("MC", 75, False),
                ("MC", 73, False),
                ("PE", 74, False),
                ("CA", 75, False),
                ("PD", 73, False),
            ]
            if starter:
                replaced = False
                updated: list[tuple[str, int, bool]] = []
                for pos, ovr, _ in default_starters:
                    if not replaced and pos == p_pos:
                        updated.append((f"{p_name} ({pos})", p_ovr, True))
                        replaced = True
                    else:
                        updated.append((pos, ovr, False))
                if not replaced:
                    updated[-2] = (f"{p_name} ({p_pos})", p_ovr, True)
                bench = [("BANCO 1", 70, False), ("BANCO 2", 69, False)]
                return updated, bench
            else:
                bench = [(f"{p_name} ({p_pos})", p_ovr, True), ("BANCO 1", 70, False)]
                return default_starters, bench

        ordered = sorted(
            club.elenco,
            key=lambda a: (1 if getattr(a, "is_usuario", False) else 0, -(getattr(a, "ovr", 70))),
        )

        # Se o usuário for titular, garante que ele entre na lista dos 11
        user_entry = None
        others = []
        for a in ordered:
            is_u = bool(getattr(a, "is_usuario", False))
            nome = p_name if is_u else str(getattr(a, "nome", "Atleta"))
            pos = p_pos if is_u else str(getattr(a, "posicao", "MC")).upper()
            ovr = p_ovr if is_u else int(getattr(a, "ovr", 70))
            item = (f"VOCÊ ({pos})" if is_u else f"{pos} • {nome.split()[0]}", ovr, is_u)
            if is_u:
                user_entry = item
            else:
                others.append(item)

        if starter and user_entry is not None:
            starters = [user_entry] + others[:10]
            bench = others[10:15]
        else:
            starters = others[:11]
            bench = ([user_entry] if user_entry is not None else []) + others[11:15]

        return starters, bench

    def _build_formation_preview(self) -> None:
        starters, bench = self._split_starters_and_bench()

        pitch = tk.Frame(self, bg="#143326", padx=12, pady=8)
        pitch.pack(fill="x", pady=(0, 6))

        tk.Label(
            pitch,
            text="TITULARES EM CAMPO (4-3-3)",
            font=("Segoe UI", 8, "bold"),
            fg="#86efac",
            bg="#143326",
        ).pack(anchor="w", pady=(0, 4))

        # Distribui até 11 titulares em 4 linhas (3 ataque, 3 meio, 4 defesa, 1 gol)
        layout_counts = [3, 3, 4, 1]
        idx = 0
        for count in layout_counts:
            row_items = starters[idx : idx + count]
            idx += count
            if not row_items:
                continue
            row = tk.Frame(pitch, bg="#143326")
            row.pack(pady=1)
            for label, ovr, is_user in row_items:
                tk.Label(
                    row,
                    text=f"{label} {ovr}",
                    font=("Segoe UI", 8, "bold" if is_user else "normal"),
                    fg="#052e16" if is_user else "#f8fafc",
                    bg="#4ade80" if is_user else "#1e293b",
                    padx=7,
                    pady=2,
                ).pack(side="left", padx=3)

        bench_box = tk.Frame(self, bg="#181c24", padx=12, pady=7)
        bench_box.pack(fill="x", pady=(0, 8))

        tk.Label(
            bench_box,
            text="RESERVAS",
            font=("Segoe UI", 8, "bold"),
            fg="#fbbf24",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 4))

        bench_row = tk.Frame(bench_box, bg="#181c24")
        bench_row.pack(anchor="w")

        if not bench:
            tk.Label(
                bench_row,
                text="Nenhum reserva listado.",
                font=("Segoe UI", 8),
                fg="#94a3b8",
                bg="#181c24",
            ).pack(side="left")
        else:
            for label, ovr, is_user in bench[:5]:
                tk.Label(
                    bench_row,
                    text=f"{label} {ovr}",
                    font=("Segoe UI", 8, "bold" if is_user else "normal"),
                    fg="#1c1917" if is_user else "#cbd5e1",
                    bg="#fbbf24" if is_user else "#1e293b",
                    padx=7,
                    pady=2,
                ).pack(side="left", padx=(0, 5))
    def _build_actions(self) -> None:
        bar = tk.Frame(self, bg="#12141a")
        bar.pack(fill="x")

        tk.Button(
            bar,
            text="VOLTAR",
            font=("Segoe UI", 9, "bold"),
            bg="#334155",
            fg="#f8fafc",
            activebackground="#475569",
            activeforeground="#ffffff",
            relief="flat",
            padx=14,
            pady=6,
            cursor="hand2",
            command=self._on_back,
        ).pack(side="left", padx=(0, 10))

        tk.Button(
            bar,
            text="JOGAR PARTIDA",
            font=("Segoe UI", 9, "bold"),
            bg="#22c55e",
            fg="#052e16",
            activebackground="#4ade80",
            activeforeground="#052e16",
            relief="flat",
            padx=18,
            pady=6,
            cursor="hand2",
            command=self._on_play,
        ).pack(side="left")

    def _on_back(self) -> None:
        self.app.show_game_screen()

    def _on_play(self) -> None:
        self.app._play_match_today()
        self.app.show_game_screen()