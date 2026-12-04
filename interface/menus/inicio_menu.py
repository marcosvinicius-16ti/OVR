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
        # PARTE DE EVENTOS RECENTES
        # =====================================================================
        self._build_events_section()

    # -------------------------------------------------------------------------
    # PARTE DO TOPO (DATA ATUAL E SEQUÊNCIA DE PRÓXIMOS JOGOS)
    # -------------------------------------------------------------------------
    def _build_top_section(self) -> None:
        top_box = tk.Frame(self, bg="#181c24", padx=14, pady=9)
        top_box.pack(fill="x", pady=(0, 10))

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
        card = tk.Frame(self, bg="#1e293b", padx=14, pady=11)
        card.pack(fill="x", pady=(0, 10))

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
            ).pack(anchor="w", pady=(4, 2))

            tk.Label(
                card,
                text=f"{self.app.current_weekday}, {self.app.current_date_str}  •  Clima: {self.clima_atual}",
                font=("Segoe UI", 9),
                fg="#cbd5e1",
                bg="#1e293b",
            ).pack(anchor="w", pady=(0, 10))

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
                pady=6,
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
            title_text = "Nenhuma partida agendada"
            sub_text = f"{self.app.current_weekday}, {self.app.current_date_str}  •  Clima: {self.clima_atual}"

        tk.Label(
            card,
            text=title_text,
            font=("Segoe UI", 13, "bold"),
            fg="#f8fafc",
            bg="#1e293b",
        ).pack(anchor="w", pady=(3, 1))

        tk.Label(
            card,
            text=sub_text,
            font=("Segoe UI", 9),
            fg="#cbd5e1",
            bg="#1e293b",
        ).pack(anchor="w", pady=(0, 10))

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

        tk.Button(
            actions,
            text="AVANÇAR P/ PRÓXIMO JOGO",
            font=("Segoe UI", 9, "bold"),
            bg="#38bdf8",
            fg="#0f172a",
            activebackground="#7dd3fc",
            activeforeground="#0f172a",
            relief="flat",
            padx=12,
            pady=5,
            cursor="hand2",
            command=self._on_advance_to_match,
        ).pack(side="left")

    # -------------------------------------------------------------------------
    # PARTE DA FORMA FÍSICA (CONDIÇÃO FÍSICA, ÚLTIMOS 3 JOGOS E NÚMEROS)
    # -------------------------------------------------------------------------
    def _build_fitness_and_form_section(self) -> None:
        fitness_box = tk.Frame(self, bg="#181c24", padx=14, pady=10)
        fitness_box.pack(fill="x", pady=(0, 10))

        tk.Label(
            fitness_box,
            text="FORMA FÍSICA E DESEMPENHO",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 4))

        tk.Label(
            fitness_box,
            text="Condição física: 100%   |   Últimos 3 jogos: -  |  -  |  -",
            font=("Segoe UI", 10, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(anchor="w")

        tk.Label(
            fitness_box,
            text="Temporada — Jogos: 0   |   Gols: 0   |   Assistências: 0",
            font=("Segoe UI", 9),
            fg="#cbd5e1",
            bg="#181c24",
        ).pack(anchor="w", pady=(3, 0))

    # -------------------------------------------------------------------------
    # PARTE DE EVENTOS RECENTES
    # -------------------------------------------------------------------------
    def _build_events_section(self) -> None:
        events_box = tk.Frame(self, bg="#181c24", padx=14, pady=10)
        events_box.pack(fill="x")

        tk.Label(
            events_box,
            text="EVENTOS RECENTES",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 4))

        recent_events = (
            "• Pré-temporada iniciada no clube.",
            "• Foco nos treinos para chegar bem ao próximo jogo.",
        )

        for event_text in recent_events:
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