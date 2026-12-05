import tkinter as tk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from interface.app_controller import AppController


class PlayerTrainingView(tk.Frame):
    POOL_TOTAL = 15
    MAX_FOCUS = 5
    TRAINABLE_ATTRS = (
        ("finalizacao", "Finalização"),
        ("passe", "Passe"),
        ("drible", "Drible"),
        ("ritmo", "Ritmo"),
        ("fisico", "Físico"),
        ("frieza", "Frieza"),
    )
    SECONDARY_POSITIONS_BY_MAIN: dict[str, tuple[str, ...]] = {
        "CA": ("PE", "PD", "MAT"),
        "PE": ("PD", "MAT", "CA"),
        "PD": ("PE", "MAT", "CA"),
        "MAT": ("MC", "CA", "PE", "PD"),
    }
    FALLBACK_POSITIONS = ("SA", "PE", "PD", "MAT", "MC")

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

        self._pos_choices: list[str] = self._get_secondary_choices(player)

        # Estado visual inicial do placeholder (sem alterar atributos reais do jogador)
        self.attr_focus: dict[str, int] = {key: 0 for key, _ in self.TRAINABLE_ATTRS}
        self.secondary_pos_focus: int = 0
        self.secondary_pos_target: str = (
            self._pos_choices[0] if self._pos_choices else "MAT"
        )
        self.secondary_mastery: int = 0  # 0 a 100 (%)

        self._build_ui()

    def _get_secondary_choices(self, player: object) -> list[str]:
        main_pos = str(getattr(player, "position", "CA") or "CA").upper().strip()
        mapped = self.SECONDARY_POSITIONS_BY_MAIN.get(main_pos)
        if mapped:
            return [pos for pos in mapped if pos != main_pos]
        return [pos for pos in self.FALLBACK_POSITIONS if pos != main_pos]

    def _used_points(self) -> int:
        return sum(self.attr_focus.values()) + self.secondary_pos_focus

    def _remaining_points(self) -> int:
        return max(0, self.POOL_TOTAL - self._used_points())

    def _handle_back(self) -> None:
        if callable(self.on_back):
            self.on_back()
            return
        parent_back = getattr(self.master, "_show_submenu_list", None)
        if callable(parent_back):
            parent_back()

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
        main_pos = str(getattr(self.player, "position", "CA") or "CA").upper().strip()

        # Área rolável (Canvas + Scrollbar)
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

        # Cabeçalho com resumo do pool de 15 pontos
        top_card = tk.Frame(self.inner_frame, bg="#181c24", padx=14, pady=10)
        top_card.pack(fill="x", padx=28, pady=(4, 10))
        top_card.grid_columnconfigure(0, weight=1)
        top_card.grid_columnconfigure(1, weight=0)

        left_info = tk.Frame(top_card, bg="#181c24")
        left_info.grid(row=0, column=0, sticky="w")

        tk.Label(
            left_info,
            text=f"Posição principal: {main_pos}  •  Mentalidade evolui fora do treino",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w")

        tk.Label(
            left_info,
            text="Máx. 5 focos por atributo ou posição secundária (prévia visual)",
            font=("Segoe UI", 9),
            fg="#cbd5e1",
            bg="#181c24",
        ).pack(anchor="w", pady=(2, 0))

        pool_box = tk.Frame(top_card, bg="#0f172a", padx=12, pady=6)
        pool_box.grid(row=0, column=1, sticky="e")

        self.pool_label = tk.Label(
            pool_box,
            text=f"{self._remaining_points()} / {self.POOL_TOTAL}",
            font=("Segoe UI", 14, "bold"),
            fg="#38bdf8",
            bg="#0f172a",
        )
        self.pool_label.pack()

        tk.Label(
            pool_box,
            text="PONTOS LIVRES",
            font=("Segoe UI", 7, "bold"),
            fg="#94a3b8",
            bg="#0f172a",
        ).pack()

        # Bloco 1: Foco de atributos (6 treináveis, 0 a 5)
        attrs_card = tk.Frame(self.inner_frame, bg="#181c24", padx=16, pady=10)
        attrs_card.pack(fill="x", padx=28, pady=(0, 10))

        tk.Label(
            attrs_card,
            text="FOCO EM ATRIBUTOS (0 A 5)",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 8))

        self._attr_widgets: dict[str, tuple[tk.Label, tk.Frame, tk.Frame]] = {}

        for attr_key, attr_label in self.TRAINABLE_ATTRS:
            row = tk.Frame(attrs_card, bg="#181c24")
            row.pack(fill="x", pady=3)
            row.grid_columnconfigure(0, weight=0)
            row.grid_columnconfigure(1, weight=1)
            row.grid_columnconfigure(2, weight=0)

            tk.Label(
                row,
                text=attr_label,
                width=14,
                font=("Segoe UI", 10, "bold"),
                fg="#e2e8f0",
                bg="#181c24",
                anchor="w",
            ).grid(row=0, column=0, sticky="w", padx=(0, 8))

            bar_bg = tk.Frame(row, bg="#262d3d", height=8)
            bar_bg.grid(row=0, column=1, sticky="ew")
            bar_bg.grid_propagate(False)

            bar_fill = tk.Frame(bar_bg, bg="#38bdf8")
            bar_fill.place(relx=0.0, rely=0.0, relwidth=0.0, relheight=1.0)

            ctrl_box = tk.Frame(row, bg="#181c24")
            ctrl_box.grid(row=0, column=2, sticky="e", padx=(10, 0))

            tk.Button(
                ctrl_box,
                text="-",
                font=("Segoe UI", 9, "bold"),
                width=2,
                bg="#1e293b",
                fg="#f8fafc",
                activebackground="#334155",
                activeforeground="#ffffff",
                relief="flat",
                cursor="hand2",
                command=lambda k=attr_key: self._change_attr_focus(k, -1),
            ).pack(side="left")

            val_lbl = tk.Label(
                ctrl_box,
                text=f"0/{self.MAX_FOCUS}",
                width=4,
                font=("Segoe UI", 9, "bold"),
                fg="#f8fafc",
                bg="#181c24",
                anchor="center",
            )
            val_lbl.pack(side="left", padx=4)

            tk.Button(
                ctrl_box,
                text="+",
                font=("Segoe UI", 9, "bold"),
                width=2,
                bg="#1e293b",
                fg="#f8fafc",
                activebackground="#334155",
                activeforeground="#ffffff",
                relief="flat",
                cursor="hand2",
                command=lambda k=attr_key: self._change_attr_focus(k, 1),
            ).pack(side="left")

            self._attr_widgets[attr_key] = (val_lbl, bar_fill, ctrl_box)

        # Bloco 2: Posição secundária (foco 0..5 + maestria + preferência/técnico)
        pos_card = tk.Frame(self.inner_frame, bg="#181c24", padx=16, pady=10)
        pos_card.pack(fill="x", padx=28, pady=(0, 8))

        tk.Label(
            pos_card,
            text="POSIÇÃO SECUNDÁRIA E MAESTRIA",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 6))

        pos_row = tk.Frame(pos_card, bg="#181c24")
        pos_row.pack(fill="x", pady=(0, 6))
        pos_row.grid_columnconfigure(0, weight=0)
        pos_row.grid_columnconfigure(1, weight=1)
        pos_row.grid_columnconfigure(2, weight=0)

        self.selected_pos_var = tk.StringVar(value=self.secondary_pos_target)

        pos_menu = tk.OptionMenu(
            pos_row,
            self.selected_pos_var,
            *self._pos_choices,
            command=self._on_secondary_pos_change,
        )
        pos_menu.config(
            font=("Segoe UI", 9, "bold"),
            width=6,
            bg="#1e293b",
            fg="#f8fafc",
            activebackground="#334155",
            activeforeground="#ffffff",
            highlightthickness=0,
            relief="flat",
        )
        pos_menu["menu"].config(
            bg="#1e293b",
            fg="#f8fafc",
            activebackground="#38bdf8",
            activeforeground="#0f172a",
        )
        pos_menu.grid(row=0, column=0, sticky="w", padx=(0, 10))

        pos_bar_bg = tk.Frame(pos_row, bg="#262d3d", height=8)
        pos_bar_bg.grid(row=0, column=1, sticky="ew")
        pos_bar_bg.grid_propagate(False)

        self.pos_focus_fill = tk.Frame(pos_bar_bg, bg="#22c55e")
        self.pos_focus_fill.place(relx=0.0, rely=0.0, relwidth=0.0, relheight=1.0)

        pos_ctrl = tk.Frame(pos_row, bg="#181c24")
        pos_ctrl.grid(row=0, column=2, sticky="e", padx=(10, 0))

        tk.Button(
            pos_ctrl,
            text="-",
            font=("Segoe UI", 9, "bold"),
            width=2,
            bg="#1e293b",
            fg="#f8fafc",
            activebackground="#334155",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            command=lambda: self._change_pos_focus(-1),
        ).pack(side="left")

        self.pos_focus_label = tk.Label(
            pos_ctrl,
            text=f"0/{self.MAX_FOCUS}",
            width=4,
            font=("Segoe UI", 9, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        )
        self.pos_focus_label.pack(side="left", padx=4)

        tk.Button(
            pos_ctrl,
            text="+",
            font=("Segoe UI", 9, "bold"),
            width=2,
            bg="#1e293b",
            fg="#f8fafc",
            activebackground="#334155",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            command=lambda: self._change_pos_focus(1),
        ).pack(side="left")

        # Barra de maestria (treino + minutos na posição quando o sistema do técnico entrar)
        mastery_row = tk.Frame(pos_card, bg="#181c24")
        mastery_row.pack(fill="x", pady=(2, 4))
        mastery_row.grid_columnconfigure(0, weight=0)
        mastery_row.grid_columnconfigure(1, weight=1)
        mastery_row.grid_columnconfigure(2, weight=0)

        tk.Label(
            mastery_row,
            text="Maestria",
            width=10,
            font=("Segoe UI", 9, "bold"),
            fg="#cbd5e1",
            bg="#181c24",
            anchor="w",
        ).grid(row=0, column=0, sticky="w", padx=(0, 8))

        mastery_bg = tk.Frame(mastery_row, bg="#262d3d", height=7)
        mastery_bg.grid(row=0, column=1, sticky="ew")
        mastery_bg.grid_propagate(False)

        self.mastery_fill = tk.Frame(mastery_bg, bg="#eab308")
        self.mastery_fill.place(
            relx=0.0,
            rely=0.0,
            relwidth=max(0.0, min(1.0, self.secondary_mastery / 100.0)),
            relheight=1.0,
        )

        self.mastery_label = tk.Label(
            mastery_row,
            text=f"{self.secondary_mastery}%",
            width=5,
            font=("Segoe UI", 9, "bold"),
            fg="#f8fafc",
            bg="#181c24",
            anchor="e",
        )
        self.mastery_label.grid(row=0, column=2, sticky="e", padx=(8, 0))

        tk.Label(
            pos_card,
            text=(
                "Sobe com foco de treino ou jogos na posição. "
                "Preferência em 2+ posições não garante escalação (decisão do técnico)."
            ),
            font=("Segoe UI", 8),
            fg="#94a3b8",
            bg="#181c24",
            anchor="w",
        ).pack(anchor="w")

        # Botão VOLTAR ao final da área rolável


        self._refresh_ui()

    def _on_secondary_pos_change(self, selected_pos: str) -> None:
        self.secondary_pos_target = str(selected_pos).upper().strip()

    def _change_attr_focus(self, attr_key: str, delta: int) -> None:
        current = self.attr_focus.get(attr_key, 0)
        new_val = current + delta
        if new_val < 0 or new_val > self.MAX_FOCUS:
            return
        if delta > 0 and self._remaining_points() <= 0:
            return
        self.attr_focus[attr_key] = new_val
        self._refresh_ui()

    def _change_pos_focus(self, delta: int) -> None:
        new_val = self.secondary_pos_focus + delta
        if new_val < 0 or new_val > self.MAX_FOCUS:
            return
        if delta > 0 and self._remaining_points() <= 0:
            return
        self.secondary_pos_focus = new_val
        self._refresh_ui()

    def _refresh_ui(self) -> None:
        remaining = self._remaining_points()
        self.pool_label.config(
            text=f"{remaining} / {self.POOL_TOTAL}",
            fg="#38bdf8" if remaining > 0 else "#22c55e",
        )

        for attr_key, (val_lbl, bar_fill, _) in self._attr_widgets.items():
            focus_val = self.attr_focus.get(attr_key, 0)
            val_lbl.config(text=f"{focus_val}/{self.MAX_FOCUS}")
            ratio = focus_val / float(self.MAX_FOCUS)
            bar_fill.place(relx=0.0, rely=0.0, relwidth=ratio, relheight=1.0)

        self.pos_focus_label.config(text=f"{self.secondary_pos_focus}/{self.MAX_FOCUS}")
        pos_ratio = self.secondary_pos_focus / float(self.MAX_FOCUS)
        self.pos_focus_fill.place(relx=0.0, rely=0.0, relwidth=pos_ratio, relheight=1.0)