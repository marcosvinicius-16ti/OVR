import tkinter as tk
from typing import TYPE_CHECKING

from randons.clima import sortear_clima

if TYPE_CHECKING:
    from interface.app_controller import AppController


class InicioMenu(tk.Frame):
    def __init__(self, parent: tk.Misc, app: "AppController") -> None:
        super().__init__(parent, bg="#12141a")
        self.app = app
        self.clima_atual = sortear_clima()

        # =====================================================================
        # PARTE DO TOPO (DATA ATUAL E SEQUÊNCIA DE PRÓXIMOS JOGOS)
        # =====================================================================
        self._build_top_section()

        # =====================================================================
        # PARTE DO PRÓXIMO JOGO E BOTÕES DE AVANÇO
        # =====================================================================
        self._build_next_match_section()

        # =====================================================================
        # PARTE DA FORMA FÍSICA (CONDIÇÃO FÍSICA, ÚLTIMOS 3 JOGOS E NÚMEROS)
        # =====================================================================
        self._build_fitness_and_form_section()

        # =====================================================================
        # PARTE DA ÚLTIMA PARTIDA SIMULADA
        # =====================================================================
        self._build_last_match_section()

        # =====================================================================
        # PARTE DE EVENTOS RECENTES
        # =====================================================================
        self._build_events_section()

    # -------------------------------------------------------------------------
    # PARTE DO TOPO (DATA ATUAL E SEQUÊNCIA DE PRÓXIMOS JOGOS)
    # -------------------------------------------------------------------------
    def _build_top_section(self) -> None:
        top_box = tk.Frame(self, bg="#181c24", padx=14, pady=8)
        top_box.pack(fill="x", pady=(0, 8))

        date_text = f"{self.app.current_date_str}  •  {self.app.current_weekday}"
        tk.Label(
            top_box,
            text=date_text,
            font=("Segoe UI", 11, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(anchor="w")

        if self.app.upcoming_matches:
            preview_items = [
                f"{m.data_str[:5]} {m.adversario}"
                for m in self.app.upcoming_matches[:3]
            ]
            upcoming_text = "Próximos: " + "  |  ".join(preview_items)
        else:
            upcoming_text = "Próximos: Nenhum jogo agendado no momento"

        tk.Label(
            top_box,
            text=upcoming_text,
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(2, 0))

    # -------------------------------------------------------------------------
    # PARTE DO PRÓXIMO JOGO E BOTÕES DE AVANÇO
    # -------------------------------------------------------------------------
    def _build_next_match_section(self) -> None:
        card = tk.Frame(self, bg="#1e293b", padx=14, pady=10)
        card.pack(fill="x", pady=(0, 8))

        if self.app.match_today is not None:
            match = self.app.match_today
            user_club_name = (
                self.app.current_club.nome
                if self.app.current_club is not None
                else (self.app.player.club if self.app.player else "Seu Clube")
            )
            user_club_ovr = (
                self.app.current_club.ovr_medio
                if self.app.current_club is not None
                else 70
            )
            opp_ovr = getattr(match, "ovr_adversario", 72)

            tk.Label(
                card,
                text=f"DIA DE JOGO  •  {match.competicao.upper()}",
                font=("Segoe UI", 8, "bold"),
                fg="#22c55e",
                bg="#1e293b",
            ).pack(anchor="w")

            tk.Label(
                card,
                text=f"{user_club_name} (OVR {user_club_ovr})  vs  {match.adversario} (OVR {opp_ovr})",
                font=("Segoe UI", 13, "bold"),
                fg="#f8fafc",
                bg="#1e293b",
            ).pack(anchor="w", pady=(3, 1))

            tk.Label(
                card,
                text=f"{self.app.current_weekday}, {self.app.current_date_str}  •  Clima: {self.clima_atual}",
                font=("Segoe UI", 9),
                fg="#cbd5e1",
                bg="#1e293b",
            ).pack(anchor="w", pady=(0, 8))

            tk.Button(
                card,
                text="IR PARA O JOGO",
                font=("Segoe UI", 9, "bold"),
                bg="#22c55e",
                fg="#052e16",
                activebackground="#4ade80",
                activeforeground="#052e16",
                relief="flat",
                padx=14,
                pady=5,
                cursor="hand2",
                command=self._on_go_to_match,
            ).pack(anchor="w")
            return

        next_match = self.app.upcoming_matches[0] if self.app.upcoming_matches else None

        comp_label = next_match.competicao.upper() if next_match else "SEM AGENDA"
        tk.Label(
            card,
            text=f"PRÓXIMO JOGO  •  {comp_label}",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#1e293b",
        ).pack(anchor="w")

        if next_match is not None:
            title_text = f"vs {next_match.adversario}"
            sub_text = f"{next_match.dia_semana}, {next_match.data_str}  •  Clima: {self.clima_atual}"
        else:
            title_text = "Sem próximos jogos no momento"
            sub_text = f"{self.app.current_weekday}, {self.app.current_date_str}  •  Clima: {self.clima_atual}"

        tk.Label(
            card,
            text=title_text,
            font=("Segoe UI", 13, "bold"),
            fg="#f8fafc",
            bg="#1e293b",
        ).pack(anchor="w", pady=(2, 1))

        tk.Label(
            card,
            text=sub_text,
            font=("Segoe UI", 9),
            fg="#cbd5e1",
            bg="#1e293b",
        ).pack(anchor="w", pady=(0, 8))

        actions = tk.Frame(card, bg="#1e293b")
        actions.pack(anchor="w")

        tk.Button(
            actions,
            text="AVANÇAR DIA",
            font=("Segoe UI", 9, "bold"),
            bg="#334155",
            fg="#f8fafc",
            activebackground="#475569",
            activeforeground="#ffffff",
            relief="flat",
            padx=12,
            pady=5,
            cursor="hand2",
            command=self._on_advance_day,
        ).pack(side="left", padx=(0, 8))

        has_next_match = bool(self.app.upcoming_matches)
        tk.Button(
            actions,
            text="AVANÇAR P/ PRÓXIMO JOGO",
            font=("Segoe UI", 9, "bold"),
            bg="#38bdf8" if has_next_match else "#1e293b",
            fg="#0f172a" if has_next_match else "#64748b",
            activebackground="#7dd3fc",
            activeforeground="#0f172a",
            relief="flat",
            padx=12,
            pady=5,
            cursor="hand2" if has_next_match else "arrow",
            state="normal" if has_next_match else "disabled",
            command=self._on_advance_to_match,
        ).pack(side="left")

    # -------------------------------------------------------------------------
    # PARTE DA FORMA FÍSICA (CONDIÇÃO FÍSICA, ÚLTIMOS 3 JOGOS E NÚMEROS)
    # -------------------------------------------------------------------------
    def _build_fitness_and_form_section(self) -> None:
        fitness_box = tk.Frame(self, bg="#181c24", padx=14, pady=8)
        fitness_box.pack(fill="x", pady=(0, 8))

        tk.Label(
            fitness_box,
            text="FORMA FÍSICA E DESEMPENHO",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 3))

        history = getattr(self.app, "match_history", None) or []
        recent_items: list[str] = []
        for item in history[-3:]:
            rating = getattr(item, "player_rating", None)
            if isinstance(rating, (int, float)):
                recent_items.append(f"{rating:.1f}")
        while len(recent_items) < 3:
            recent_items.append("-")

        recent_str = "  |  ".join(recent_items)

        tk.Label(
            fitness_box,
            text=f"Condição física: 100%   |   Últimas notas (3): {recent_str}",
            font=("Segoe UI", 10, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(anchor="w")

        stats = getattr(self.app.player, "career_stats", None) if self.app.player else None
        games = int(stats.get("games", 0)) if isinstance(stats, dict) else 0
        goals = int(stats.get("goals", 0)) if isinstance(stats, dict) else 0
        assists = int(stats.get("assists", 0)) if isinstance(stats, dict) else 0

        tk.Label(
            fitness_box,
            text=f"Temporada — Jogos: {games}   |   Gols: {goals}   |   Assistências: {assists}",
            font=("Segoe UI", 9),
            fg="#cbd5e1",
            bg="#181c24",
        ).pack(anchor="w", pady=(2, 0))

    # -------------------------------------------------------------------------
    # PARTE DA ÚLTIMA PARTIDA SIMULADA
    # -------------------------------------------------------------------------
    def _build_last_match_section(self) -> None:
        box = tk.Frame(self, bg="#181c24", padx=14, pady=8)
        box.pack(fill="x", pady=(0, 8))

        tk.Label(
            box,
            text="ÚLTIMA PARTIDA",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 2))

        result = getattr(self.app, "last_match_result", None)
        if result is None:
            tk.Label(
                box,
                text="Nenhuma partida disputada ainda.",
                font=("Segoe UI", 9),
                fg="#94a3b8",
                bg="#181c24",
            ).pack(anchor="w")
            return

        comp_prefix = f"{result.competition} • " if getattr(result, "competition", "") else ""
        tk.Label(
            box,
            text=f"{comp_prefix}{result.home_team}  {result.home_goals} x {result.away_goals}  {result.away_team}",
            font=("Segoe UI", 10, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(anchor="w")

        tk.Label(
            box,
            text=(
                f"Você: {result.player_minutes}'  |  "
                f"Gols: {result.player_goals}  |  "
                f"Assist.: {result.player_assists}  |  "
                f"Nota: {result.player_rating:.1f}"
            ),
            font=("Segoe UI", 9),
            fg="#cbd5e1",
            bg="#181c24",
        ).pack(anchor="w", pady=(2, 0))

    # -------------------------------------------------------------------------
    # PARTE DE EVENTOS RECENTES
    # -------------------------------------------------------------------------
    def _build_events_section(self) -> None:
        events_box = tk.Frame(self, bg="#181c24", padx=14, pady=8)
        events_box.pack(fill="x")

        tk.Label(
            events_box,
            text="EVENTOS RECENTES",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 3))

        recent_events = [
            "• Pré-temporada iniciada no clube.",
            "• Foco nos treinos para chegar bem ao próximo jogo.",
        ]

        last_res = getattr(self.app, "last_match_result", None)
        if last_res is not None:
            recent_events.insert(
                0,
                f"• Partida encerrada em {last_res.date_str}: {last_res.home_team} {last_res.home_goals}x{last_res.away_goals} {last_res.away_team}.",
            )

        for event_text in recent_events[:2]:
            tk.Label(
                events_box,
                text=event_text,
                font=("Segoe UI", 9),
                fg="#cbd5e1",
                bg="#181c24",
            ).pack(anchor="w", pady=1)

    # -------------------------------------------------------------------------
    # AÇÕES DE AVANÇO
    # -------------------------------------------------------------------------
    def _on_advance_day(self) -> None:
        self.app.advance_day()

    def _on_advance_to_match(self) -> None:
        self.app.advance_to_next_match()

    def _on_go_to_match(self) -> None:
        self.app.go_to_match()