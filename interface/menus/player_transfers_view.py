import tkinter as tk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from interface.app_controller import AppController


class PlayerTransfersView(tk.Frame):
    DEFAULT_CLUB_CHOICES = (
        "Nenhum",
        "Real Madrid",
        "Barcelona",
        "Manchester City",
        "Liverpool",
        "Arsenal",
        "Bayern de Munique",
        "Paris Saint-Germain",
        "Inter de Milão",
        "AC Milan",
        "Flamengo",
        "Palmeiras",
    )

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

        # Estado visual inicial do placeholder (será ligado ao motor de mercado depois)
        self.window_open: bool = bool(getattr(player, "transfer_window_open", False))
        self.days_until_close: int = int(getattr(player, "transfer_days_left", 18) or 18)
        self.offers: list[dict[str, object]] = list(
            getattr(player, "transfer_offers", []) or []
        )

        self._club_choices: list[str] = self._build_club_choices()
        saved_target = str(getattr(player, "target_club", "Nenhum") or "Nenhum").strip()
        self.target_club: str = (
            saved_target if saved_target in self._club_choices else "Nenhum"
        )

        self._build_ui()

    def _build_club_choices(self) -> list[str]:
        current_club = str(getattr(self.player, "club", "") or "").strip()
        clubs = [c for c in self.DEFAULT_CLUB_CHOICES if c != current_club]
        return clubs if clubs else ["Nenhum"]

    def _estimate_market_value(self) -> str:
        raw_value = getattr(self.player, "market_value", None)
        if isinstance(raw_value, (int, float)) and raw_value > 0:
            return self._format_currency(float(raw_value))

        # Estimativa visual provisória baseada em OVR e idade
        ovr = float(getattr(self.player, "overall", 65) or 65)
        age = int(getattr(self.player, "age", 18) or 18)

        base_millions = max(0.5, ((ovr - 55.0) ** 1.65) * 0.18)
        if age <= 21:
            age_factor = 1.25
        elif age <= 26:
            age_factor = 1.10
        elif age <= 30:
            age_factor = 0.85
        else:
            age_factor = 0.55

        estimated = base_millions * age_factor * 1_000_000
        return self._format_currency(estimated)

    @staticmethod
    def _format_currency(amount: float) -> str:
        if amount >= 1_000_000:
            return f"€ {amount / 1_000_000:.1f}M"
        if amount >= 1_000:
            return f"€ {amount / 1_000:.0f} mil"
        return f"€ {amount:.0f}"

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

        # 1. TOPO: Valor de Mercado
        value_card = tk.Frame(self.inner_frame, bg="#181c24", padx=16, pady=12)
        value_card.pack(fill="x", padx=28, pady=(4, 10))
        value_card.grid_columnconfigure(0, weight=1)
        value_card.grid_columnconfigure(1, weight=0)

        left_val = tk.Frame(value_card, bg="#181c24")
        left_val.grid(row=0, column=0, sticky="w")

        tk.Label(
            left_val,
            text="VALOR DE MERCADO ESTIMADO",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w")

        tk.Label(
            left_val,
            text="Baseado em idade, OVR atual e desempenho recente",
            font=("Segoe UI", 8),
            fg="#cbd5e1",
            bg="#181c24",
        ).pack(anchor="w", pady=(2, 0))

        val_badge = tk.Frame(value_card, bg="#0f172a", padx=14, pady=8)
        val_badge.grid(row=0, column=1, sticky="e")

        self.market_value_label = tk.Label(
            val_badge,
            text=self._estimate_market_value(),
            font=("Segoe UI", 14, "bold"),
            fg="#22c55e",
            bg="#0f172a",
        )
        self.market_value_label.pack()

        # 2. MEIO: Status da Janela & Caixa de Propostas
        window_card = tk.Frame(self.inner_frame, bg="#181c24", padx=16, pady=12)
        window_card.pack(fill="x", padx=28, pady=(0, 10))

        header_row = tk.Frame(window_card, bg="#181c24")
        header_row.pack(fill="x", pady=(0, 8))
        header_row.grid_columnconfigure(0, weight=1)
        header_row.grid_columnconfigure(1, weight=0)

        tk.Label(
            header_row,
            text="JANELA DE TRANSFERÊNCIAS & PROPOSTAS",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).grid(row=0, column=0, sticky="w")

        status_text = "ABERTA" if self.window_open else "FECHADA"
        status_fg = "#22c55e" if self.window_open else "#f59e0b"
        tk.Label(
            header_row,
            text=status_text,
            font=("Segoe UI", 8, "bold"),
            fg=status_fg,
            bg="#0f172a",
            padx=8,
            pady=2,
        ).grid(row=0, column=1, sticky="e")

        self.proposals_box = tk.Frame(window_card, bg="#0f172a", padx=14, pady=12)
        self.proposals_box.pack(fill="x")

        self._render_proposals_content()

        # 3. ABAIXO: Time Alvo (Disponibilidade / Interesse)
        target_card = tk.Frame(self.inner_frame, bg="#181c24", padx=16, pady=12)
        target_card.pack(fill="x", padx=28, pady=(0, 12))

        tk.Label(
            target_card,
            text="TIME ALVO (DISPONIBILIDADE DE MERCADO)",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 6))

        target_row = tk.Frame(target_card, bg="#181c24")
        target_row.pack(fill="x", pady=(0, 6))
        target_row.grid_columnconfigure(0, weight=0)
        target_row.grid_columnconfigure(1, weight=1)

        tk.Label(
            target_row,
            text="Clube desejado:",
            font=("Segoe UI", 9, "bold"),
            fg="#e2e8f0",
            bg="#181c24",
        ).grid(row=0, column=0, sticky="w", padx=(0, 10))

        self.target_var = tk.StringVar(value=self.target_club)
        target_menu = tk.OptionMenu(
            target_row,
            self.target_var,
            *self._club_choices,
            command=self._on_target_change,
        )
        target_menu.config(
            font=("Segoe UI", 9, "bold"),
            width=20,
            bg="#1e293b",
            fg="#f8fafc",
            activebackground="#334155",
            activeforeground="#ffffff",
            highlightthickness=0,
            relief="flat",
        )
        target_menu["menu"].config(
            bg="#1e293b",
            fg="#f8fafc",
            activebackground="#38bdf8",
            activeforeground="#0f172a",
        )
        target_menu.grid(row=0, column=1, sticky="w")

        self.target_feedback_label = tk.Label(
            target_card,
            text=self._get_target_description(),
            font=("Segoe UI", 8),
            fg="#94a3b8",
            bg="#181c24",
            anchor="w",
            justify="left",
            wraplength=420,
        )
        self.target_feedback_label.pack(fill="x", anchor="w")

        target_card.bind(
            "<Configure>",
            lambda e: self.target_feedback_label.config(
                wraplength=max(220, e.width - 36)
            ),
        )
        self.target_feedback_label.pack(anchor="w")

    def _render_proposals_content(self) -> None:
        for child in self.proposals_box.winfo_children():
            child.destroy()

        if not self.window_open:
            tk.Label(
                self.proposals_box,
                text="A janela ainda não está aberta, não chegará propostas.",
                font=("Segoe UI", 9),
                fg="#cbd5e1",
                bg="#0f172a",
                anchor="w",
            ).pack(anchor="w")
            return

        if not self.offers:
            tk.Label(
                self.proposals_box,
                text=(
                    f"Ainda sem propostas, o mercado fecha em "
                    f"{self.days_until_close} dias."
                ),
                font=("Segoe UI", 9),
                fg="#cbd5e1",
                bg="#0f172a",
                anchor="w",
            ).pack(anchor="w")
            return

        for offer in self.offers:
            club_name = str(offer.get("club", "Clube Interessado"))
            raw_fee = offer.get("fee", 0)
            fee_str = (
                self._format_currency(float(raw_fee))
                if isinstance(raw_fee, (int, float))
                else str(raw_fee)
            )

            offer_row = tk.Frame(self.proposals_box, bg="#181c24", padx=10, pady=8)
            offer_row.pack(fill="x", pady=3)
            offer_row.grid_columnconfigure(0, weight=1)
            offer_row.grid_columnconfigure(1, weight=0)

            tk.Label(
                offer_row,
                text=club_name,
                font=("Segoe UI", 10, "bold"),
                fg="#f8fafc",
                bg="#181c24",
            ).grid(row=0, column=0, sticky="w")

            tk.Label(
                offer_row,
                text=f"Oferta: {fee_str}",
                font=("Segoe UI", 9, "bold"),
                fg="#38bdf8",
                bg="#181c24",
            ).grid(row=0, column=1, sticky="e")

    def _get_target_description(self) -> str:
        if self.target_club == "Nenhum":
            return (
                "Nenhum time alvo definido. Você pode marcar um clube para "
                "aumentar a chance de sondagens na janela."
            )
        return (
            f"Alvo atual: {self.target_club}. Aumenta a chance de receber proposta "
            "desse clube na janela (depende do encaixe de OVR + desempenho)."
        )

    def _on_target_change(self, selected: str) -> None:
        self.target_club = str(selected).strip()
        self.target_feedback_label.config(text=self._get_target_description())