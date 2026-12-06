import tkinter as tk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from interface.app_controller import AppController


class PlayerStatsView(tk.Frame):
    PERIOD_OPTIONS = ("Temporada Atual", "Temporadas Passadas", "Carreira")
    COMPETITION_OPTIONS = (
        "Todas as Competições",
        "Liga Nacional",
        "Copa Nacional",
        "Copa Continental",
    )
    CONTEXT_OPTIONS = ("Geral", "Por Posição")

    def __init__(
        self,
        parent: tk.Misc,
        app: "AppController",
        player: object,
        on_back: object = None,
    ) -> None:
        super().__init__(parent, bg="#12141a")
        self.app = app
        self.player = player
        self.on_back = on_back

        self.selected_period: str = "Temporada Atual"
        self.selected_season: str = "2026/27"
        self.selected_competition: str = "Todas as Competições"
        self.selected_context: str = "Geral"

        self._past_seasons = ("2025/26", "2024/25")
        self._build_ui()

    def _on_mousewheel(self, event: tk.Event) -> None:
        if getattr(event, "num", None) == 4:
            self.canvas.yview_scroll(-1, "units")
        elif getattr(event, "num", None) == 5:
            self.canvas.yview_scroll(1, "units")
        elif getattr(event, "delta", 0):
            steps = int(-1 * (event.delta / 120))
            if steps == 0:
                steps = -1 if event.delta > 0 else 1
            self.canvas.yview_scroll(steps, "units")

    def _bind_scroll_events(self, _event: object = None) -> None:
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)

    def _unbind_scroll_events(self, _event: object = None) -> None:
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")

    def _build_ui(self) -> None:
        scroll_container = tk.Frame(self, bg="#12141a")
        scroll_container.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(
            scroll_container,
            bg="#12141a",
            highlightthickness=0,
            bd=0,
        )
        scrollbar = tk.Scrollbar(
            scroll_container,
            orient="vertical",
            command=self.canvas.yview,
        )
        self.canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.inner_frame = tk.Frame(self.canvas, bg="#12141a")
        self._canvas_window_id = self.canvas.create_window(
            (0, 0),
            window=self.inner_frame,
            anchor="nw",
        )

        self.inner_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )
        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfig(self._canvas_window_id, width=e.width),
        )

        self.canvas.bind("<Enter>", self._bind_scroll_events)
        self.canvas.bind("<Leave>", self._unbind_scroll_events)
        self.bind("<Destroy>", self._unbind_scroll_events)

        # 1. Filtros de recorte (Temporada / Competição / Contexto)
        filters_card = tk.Frame(self.inner_frame, bg="#181c24", padx=16, pady=12)
        filters_card.pack(fill="x", padx=28, pady=(4, 10))

        tk.Label(
            filters_card,
            text="FILTROS E ESCOPO DE ANÁLISE",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 8))

        controls_row = tk.Frame(filters_card, bg="#181c24")
        controls_row.pack(fill="x")

        self.period_var = tk.StringVar(value=self.selected_period)
        self.season_var = tk.StringVar(value=self._past_seasons[0])
        self.comp_var = tk.StringVar(value=self.selected_competition)
        self.context_var = tk.StringVar(value=self.selected_context)

        self._add_dropdown(
            controls_row,
            "Período:",
            self.period_var,
            self.PERIOD_OPTIONS,
            self._on_filter_change,
        )
        self.season_dropdown = self._add_dropdown(
            controls_row,
            "Temporada:",
            self.season_var,
            self._past_seasons,
            self._on_filter_change,
        )
        self._add_dropdown(
            controls_row,
            "Competição:",
            self.comp_var,
            self.COMPETITION_OPTIONS,
            self._on_filter_change,
        )
        self._add_dropdown(
            controls_row,
            "Contexto:",
            self.context_var,
            self.CONTEXT_OPTIONS,
            self._on_filter_change,
        )

        self.filter_summary_label = tk.Label(
            filters_card,
            text="",
            font=("Segoe UI", 8),
            fg="#94a3b8",
            bg="#181c24",
            anchor="w",
        )
        self.filter_summary_label.pack(anchor="w", pady=(8, 0))

        # 2. Participação e Presença
        self._build_stat_section(
            "PARTICIPAÇÃO E PRESENÇA",
            (
                ("Jogos", "0"),
                ("Titular / Reserva", "0 / 0"),
                ("Minutos Jogados", "0'"),
                ("Média Min / Jogo", "0.0'"),
            ),
        )

        # 3. Ataque e Criação (totais e ritmos/frequência)
        self._build_stat_section(
            "ATAQUE E CRIAÇÃO",
            (
                ("Gols", "0"),
                ("Assistências", "0"),
                ("G + A", "0"),
                ("Minutos p/ Gol", "-"),
                ("Minutos p/ Assist.", "-"),
                ("Minutos p/ G+A", "-"),
                ("Finalizações / Conv.", "0 (0.0%)"),
                ("Passes Decisivos", "0"),
                ("Chances Criadas", "0"),
            ),
        )

        # 4. Eficiência e Regularidade
        self._build_stat_section(
            "EFICIÊNCIA E REGULARIDADE",
            (
                ("Gols / 90'", "0.00"),
                ("Assistências / 90'", "0.00"),
                ("G+A / 90'", "0.00"),
                ("Nota Média", "-"),
            ),
        )

        # 5. Ações, Erros e % de Acerto
        self._build_stat_section(
            "AÇÕES, ERROS E % DE ACERTO",
            (
                ("Dribles (Tent / Cert / Err)", "0 / 0 / 0"),
                ("% Acerto Drible", "0.0%"),
                ("Passes Certos / Errados", "0 / 0"),
                ("% Acerto Passe", "0.0%"),
                ("Bolas Longas (Cert / Err)", "0 / 0"),
                ("% Bola Longa", "0.0%"),
                ("Cruzamentos (Cert / Err)", "0 / 0"),
                ("% Cruzamento", "0.0%"),
            ),
        )

        # 6. Contexto / Desempenho por Posição
        pos_card = tk.Frame(self.inner_frame, bg="#181c24", padx=16, pady=12)
        pos_card.pack(fill="x", padx=28, pady=(0, 14))

        tk.Label(
            pos_card,
            text="CONTEXTO POR POSIÇÃO",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 6))

        tk.Label(
            pos_card,
            text=(
                "Separar por posição principal vs. secundárias entra quando o motor "
                "registrar os minutos e ações de cada partida."
            ),
            font=("Segoe UI", 8),
            fg="#cbd5e1",
            bg="#181c24",
            anchor="w",
            justify="left",
        ).pack(anchor="w")

        self._update_filter_state()

    def _add_dropdown(
        self,
        parent: tk.Frame,
        label_text: str,
        var: tk.StringVar,
        options: tuple[str, ...],
        callback: object,
    ) -> tk.OptionMenu:
        box = tk.Frame(parent, bg="#181c24")
        box.pack(side="left", padx=(0, 14), pady=(0, 4))

        tk.Label(
            box,
            text=label_text,
            font=("Segoe UI", 8, "bold"),
            fg="#cbd5e1",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 2))

        menu = tk.OptionMenu(box, var, *options, command=callback)
        menu.config(
            font=("Segoe UI", 9, "bold"),
            bg="#1e293b",
            fg="#f8fafc",
            activebackground="#334155",
            activeforeground="#ffffff",
            highlightthickness=0,
            relief="flat",
        )
        menu["menu"].config(
            bg="#1e293b",
            fg="#f8fafc",
            activebackground="#38bdf8",
            activeforeground="#0f172a",
        )
        menu.pack(anchor="w")
        return menu

    def _build_stat_section(
        self,
        title: str,
        items: tuple[tuple[str, str], ...],
    ) -> None:
        card = tk.Frame(self.inner_frame, bg="#181c24", padx=16, pady=12)
        card.pack(fill="x", padx=28, pady=(0, 10))

        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 8))

        grid = tk.Frame(card, bg="#181c24")
        grid.pack(fill="x")

        cols = 3
        for idx, (label, default_val) in enumerate(items):
            r = idx // cols
            c = idx % cols
            grid.grid_columnconfigure(c, weight=1, uniform="stats_col")

            tile = tk.Frame(grid, bg="#0f172a", padx=10, pady=8)
            tile.grid(row=r, column=c, sticky="nsew", padx=4, pady=4)

            tk.Label(
                tile,
                text=label,
                font=("Segoe UI", 8),
                fg="#94a3b8",
                bg="#0f172a",
                anchor="w",
            ).pack(anchor="w")

            tk.Label(
                tile,
                text=default_val,
                font=("Segoe UI", 10, "bold"),
                fg="#f8fafc",
                bg="#0f172a",
                anchor="w",
            ).pack(anchor="w", pady=(2, 0))

    def _on_filter_change(self, _value: object = None) -> None:
        self._update_filter_state()

    def _update_filter_state(self) -> None:
        period = self.period_var.get()
        comp = self.comp_var.get()
        ctx = self.context_var.get()

        if period == "Temporadas Passadas":
            self.season_dropdown.config(state="normal")
            period_desc = f"Temporada {self.season_var.get()}"
        else:
            self.season_dropdown.config(state="disabled")
            period_desc = period

        self.filter_summary_label.config(
            text=f"Visualização (placeholder): {period_desc} • {comp} • {ctx}"
        )