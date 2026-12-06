import tkinter as tk
from collections import Counter
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from interface.app_controller import AppController


class PlayerAwardsView(tk.Frame):
    FILTER_MODES = ("Ao todo", "Por temporada", "Por time")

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

        # Estrutura esperada quando houver dados futuramente:
        # lista de dicts ex.: {"name": "Jogador do Mês", "season": "2026/27", "club": "Clube X"}
        raw_awards = getattr(player, "awards", None) or getattr(player, "individual_awards", None) or []
        self.awards: list[dict[str, str]] = self._normalize_awards(raw_awards)

        self._seasons: list[str] = self._extract_seasons()
        self._clubs: list[str] = self._extract_clubs()

        self.filter_mode: str = "Ao todo"
        self.selected_season: str = self._seasons[0] if self._seasons else "2026/27"
        self.selected_club: str = (
            self._clubs[0]
            if self._clubs
            else (str(getattr(player, "club", "") or "").strip() or "Clube Atual")
        )

        self._build_ui()

    @staticmethod
    def _normalize_awards(raw_awards: object) -> list[dict[str, str]]:
        if not isinstance(raw_awards, (list, tuple)):
            return []
        normalized: list[dict[str, str]] = []
        for item in raw_awards:
            if isinstance(item, dict):
                name = str(item.get("name") or item.get("title") or "").strip()
                if not name:
                    continue
                season = str(item.get("season") or item.get("temporada") or "").strip()
                club = str(item.get("club") or item.get("team") or item.get("time") or "").strip()
                normalized.append({"name": name, "season": season, "club": club})
            elif isinstance(item, str) and item.strip():
                normalized.append({"name": item.strip(), "season": "", "club": ""})
        return normalized

    def _extract_seasons(self) -> list[str]:
        seasons = sorted(
            {a["season"] for a in self.awards if a.get("season")},
            reverse=True,
        )
        return seasons if seasons else ["2026/27", "2025/26"]

    def _extract_clubs(self) -> list[str]:
        clubs = sorted({a["club"] for a in self.awards if a.get("club")})
        if clubs:
            return clubs
        current_club = str(getattr(self.player, "club", "") or "").strip()
        return [current_club] if current_club else ["Clube Atual"]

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

        # 1. Card de Filtros (Ao todo / Por temporada / Por time)
        filter_card = tk.Frame(self.inner_frame, bg="#181c24", padx=16, pady=12)
        filter_card.pack(fill="x", padx=28, pady=(4, 10))

        tk.Label(
            filter_card,
            text="FILTRO DE CONQUISTAS",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 8))

        controls_row = tk.Frame(filter_card, bg="#181c24")
        controls_row.pack(fill="x")

        self.mode_var = tk.StringVar(value=self.filter_mode)
        self.season_var = tk.StringVar(value=self.selected_season)
        self.club_var = tk.StringVar(value=self.selected_club)

        self.mode_menu = self._create_dropdown(
            controls_row,
            "Visualizar:",
            self.mode_var,
            self.FILTER_MODES,
            self._on_filter_change,
        )
        self.season_box, self.season_menu = self._create_dropdown_with_box(
            controls_row,
            "Temporada:",
            self.season_var,
            tuple(self._seasons),
            self._on_filter_change,
        )
        self.club_box, self.club_menu = self._create_dropdown_with_box(
            controls_row,
            "Time:",
            self.club_var,
            tuple(self._clubs),
            self._on_filter_change,
        )

        # 2. Lista de Prêmios Empilhados
        self.awards_card = tk.Frame(self.inner_frame, bg="#181c24", padx=16, pady=12)
        self.awards_card.pack(fill="x", padx=28, pady=(0, 12))

        tk.Label(
            self.awards_card,
            text="GALERIA INDIVIDUAL",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 8))

        self.list_container = tk.Frame(self.awards_card, bg="#0f172a", padx=14, pady=12)
        self.list_container.pack(fill="x")

        self._refresh_view()

    def _create_dropdown(
        self,
        parent: tk.Frame,
        label_text: str,
        var: tk.StringVar,
        options: tuple[str, ...],
        command: object,
    ) -> tk.OptionMenu:
        _box, menu = self._create_dropdown_with_box(parent, label_text, var, options, command)
        return menu

    def _create_dropdown_with_box(
        self,
        parent: tk.Frame,
        label_text: str,
        var: tk.StringVar,
        options: tuple[str, ...],
        command: object,
    ) -> tuple[tk.Frame, tk.OptionMenu]:
        box = tk.Frame(parent, bg="#181c24")
        box.pack(side="left", padx=(0, 14))

        tk.Label(
            box,
            text=label_text,
            font=("Segoe UI", 8, "bold"),
            fg="#cbd5e1",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 2))

        menu = tk.OptionMenu(box, var, *options, command=command)
        menu.config(
            font=("Segoe UI", 9, "bold"),
            width=16,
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
        return box, menu

    def _on_filter_change(self, _value: object = None) -> None:
        self.filter_mode = self.mode_var.get()
        self.selected_season = self.season_var.get()
        self.selected_club = self.club_var.get()
        self._refresh_view()

    def _get_filtered_awards(self) -> list[dict[str, str]]:
        if self.filter_mode == "Por temporada":
            return [a for a in self.awards if a.get("season") == self.selected_season]
        if self.filter_mode == "Por time":
            return [a for a in self.awards if a.get("club") == self.selected_club]
        return list(self.awards)

    def _refresh_view(self) -> None:
        # Mostra apenas o seletor relevante para o modo escolhido
        self.season_box.pack_forget()
        self.club_box.pack_forget()

        if self.filter_mode == "Por temporada":
            self.season_box.pack(side="left", padx=(0, 14))
        elif self.filter_mode == "Por time":
            self.club_box.pack(side="left", padx=(0, 14))

        for child in self.list_container.winfo_children():
            child.destroy()

        filtered = self._get_filtered_awards()
        if not filtered:
            tk.Label(
                self.list_container,
                text="Nenhum prêmio individual ainda",
                font=("Segoe UI", 10),
                fg="#cbd5e1",
                bg="#0f172a",
                anchor="w",
            ).pack(anchor="w")
            return

        counts = Counter(item["name"] for item in filtered)
        for award_name, count in counts.items():
            display_name = f"{award_name} ({count}x)" if count > 1 else award_name

            row = tk.Frame(self.list_container, bg="#181c24", padx=12, pady=8)
            row.pack(fill="x", pady=3)

            tk.Label(
                row,
                text=display_name,
                font=("Segoe UI", 10, "bold"),
                fg="#f8fafc" if count == 1 else "#38bdf8",
                bg="#181c24",
                anchor="w",
            ).pack(anchor="w")