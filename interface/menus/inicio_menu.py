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

        tk.Label(
            top_box,
            text="05/01/2026  •  Segunda-feira",
            font=("Segoe UI", 11, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(anchor="w")

        tk.Label(
            top_box,
            text="Próximos: 10/01 Rival FC  |  17/01 Atlético Sul  |  24/01 Real Norte",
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

        tk.Label(
            card,
            text="PRÓXIMO JOGO  •  COMPETIÇÃO: A DEFINIR",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#1e293b",
        ).pack(anchor="w")

        tk.Label(
            card,
            text="vs Rival FC (Casa)",
            font=("Segoe UI", 13, "bold"),
            fg="#f8fafc",
            bg="#1e293b",
        ).pack(anchor="w", pady=(3, 1))

        tk.Label(
            card,
            text=f"Sábado, 10/01  •  Clima: {self.clima_atual}",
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
    # AÇÕES DE AVANÇO (LÓGICA FUTURA)
    # -------------------------------------------------------------------------
    def _on_advance_day(self) -> None:
        pass

    def _on_advance_to_match(self) -> None:
        pass