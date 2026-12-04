import tkinter as tk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from interface.app_controller import AppController


class EquipeMenu(tk.Frame):
    SUBMENUS = (
        "VISÃO GERAL",
        "ELENCO",
        "COMPETIÇÕES",
        "CONFIANÇA DA DIREÇÃO",
    )

    POSITION_ORDER = (
        "GL",
        "ZAG",
        "LD",
        "LE",
        "VOL",
        "MC",
        "MAT",
        "PD",
        "PE",
        "CA",
    )

    def __init__(self, parent: tk.Misc, app: "AppController") -> None:
        super().__init__(parent, bg="#12141a")
        self.app = app
        self.active_submenu = "VISÃO GERAL"
        self.submenu_buttons: dict[str, tk.Button] = {}
        self.squad_sort_mode = "POSICAO"  # "POSICAO" ou "OVR"

        # =====================================================================
        # PARTE DA BARRA DE SUBMENUS (NAVEGAÇÃO INTERNA DA EQUIPE)
        # =====================================================================
        self._build_submenu_bar()

        # =====================================================================
        # PARTE DO CONTEÚDO DINÂMICO DO SUBMENU SELECIONADO
        # =====================================================================
        self.content_area = tk.Frame(self, bg="#12141a")
        self.content_area.pack(fill="both", expand=True)

        self._render_active_submenu()

    # -------------------------------------------------------------------------
    # BARRA SUPERIOR DE SUBMENUS
    # -------------------------------------------------------------------------
    def _build_submenu_bar(self) -> None:
        bar = tk.Frame(self, bg="#181c24")
        bar.pack(fill="x", pady=(0, 12))

        for idx, name in enumerate(self.SUBMENUS):
            bar.grid_columnconfigure(idx, weight=1)
            btn = tk.Button(
                bar,
                text=name,
                font=("Segoe UI", 9, "bold"),
                relief="flat",
                bd=0,
                pady=9,
                cursor="hand2",
                command=lambda sub=name: self._select_submenu(sub),
            )
            btn.grid(row=0, column=idx, sticky="nsew")
            self.submenu_buttons[name] = btn

        self._refresh_submenu_styles()

    def _select_submenu(self, submenu_name: str) -> None:
        if submenu_name == self.active_submenu:
            return
        self.active_submenu = submenu_name
        self._refresh_submenu_styles()
        self._render_active_submenu()

    def _refresh_submenu_styles(self) -> None:
        for name, btn in self.submenu_buttons.items():
            if name == self.active_submenu:
                btn.config(
                    bg="#38bdf8",
                    fg="#0f172a",
                    activebackground="#38bdf8",
                    activeforeground="#0f172a",
                )
            else:
                btn.config(
                    bg="#181c24",
                    fg="#cbd5e1",
                    activebackground="#1e293b",
                    activeforeground="#f8fafc",
                )

    # -------------------------------------------------------------------------
    # ROTEADOR DE SUBMENUS DA EQUIPE
    # -------------------------------------------------------------------------
    # -------------------------------------------------------------------------
    # ROTEADOR DE SUBMENUS DA EQUIPE
    # -------------------------------------------------------------------------
    # -------------------------------------------------------------------------
    # ROTEADOR DE SUBMENUS DA EQUIPE
    # -------------------------------------------------------------------------
    def _render_active_submenu(self) -> None:
        for widget in self.content_area.winfo_children():
            widget.destroy()

        if self.active_submenu == "VISÃO GERAL":
            self._build_visao_geral()
        elif self.active_submenu == "ELENCO":
            self._build_elenco()
        elif self.active_submenu == "COMPETIÇÕES":
            self._build_competicoes()
        elif self.active_submenu == "CONFIANÇA DA DIREÇÃO":
            self._build_confianca_direcao()
    # =========================================================================
    # SUBMENU 1: VISÃO GERAL
    # =========================================================================
    def _build_visao_geral(self) -> None:
        # ---------------------------------------------------------------------
        # PARTE DO CLUBE E OVR MÉDIO DA EQUIPE
        # ---------------------------------------------------------------------
        club_card = tk.Frame(self.content_area, bg="#181c24", padx=16, pady=14)
        club_card.pack(fill="x", pady=(0, 12))

        player = getattr(self.app, "player", None)
        club = getattr(self.app, "current_club", None)

        club_name = (
            club.nome
            if club is not None
            else (getattr(player, "club", None) or "Clube Atual (A definir)")
        )
        team_ovr = club.ovr_medio if club is not None else 72
        tk.Label(
            club_card,
            text="CLUBE ATUAL",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w")

        tk.Label(
            club_card,
            text=club_name,
            font=("Segoe UI", 15, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(anchor="w", pady=(3, 4))

        tk.Label(
            club_card,
            text=f"OVR Médio da Equipe: {team_ovr}",
            font=("Segoe UI", 10, "bold"),
            fg="#cbd5e1",
            bg="#181c24",
        ).pack(anchor="w")

        # ---------------------------------------------------------------------
        # PARTE DA CHANCE DE SER TITULAR (BARRA DE 0% A 100%)
        # ---------------------------------------------------------------------
        starter_card = tk.Frame(self.content_area, bg="#181c24", padx=16, pady=14)
        starter_card.pack(fill="x")

        starter_chance = 45  # Placeholder (0 a 100); depois usa OVR + notas recentes

        header_row = tk.Frame(starter_card, bg="#181c24")
        header_row.pack(fill="x", pady=(0, 8))

        tk.Label(
            header_row,
            text="CHANCE DE SER TITULAR",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(side="left")

        tk.Label(
            header_row,
            text=f"{starter_chance}%",
            font=("Segoe UI", 11, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(side="right")

        bar_bg = tk.Frame(starter_card, bg="#0f172a", height=16)
        bar_bg.pack(fill="x")
        bar_bg.pack_propagate(False)

        fill_ratio = max(0.0, min(1.0, starter_chance / 100.0))
        bar_color = self._get_starter_bar_color(starter_chance)

        bar_fill = tk.Frame(bar_bg, bg=bar_color)
        bar_fill.place(relx=0.0, rely=0.0, relwidth=fill_ratio, relheight=1.0)

        scale_row = tk.Frame(starter_card, bg="#181c24")
        scale_row.pack(fill="x", pady=(4, 0))

        tk.Label(scale_row, text="0%", font=("Segoe UI", 8), fg="#64748b", bg="#181c24").pack(side="left")
        tk.Label(scale_row, text="50%", font=("Segoe UI", 8), fg="#64748b", bg="#181c24").pack(side="left", expand=True)
        tk.Label(scale_row, text="100%", font=("Segoe UI", 8), fg="#64748b", bg="#181c24").pack(side="right")

    def _get_starter_bar_color(self, chance: int) -> str:
        if chance >= 70:
            return "#22c55e"
        if chance >= 40:
            return "#38bdf8"
        return "#f59e0b"

    # =========================================================================
    # SUBMENU 2: ELENCO (PLANTEL COMPLETO + CONCORRÊNCIA NA POSIÇÃO)
    # =========================================================================
    def _build_elenco(self) -> None:
        player = getattr(self.app, "player", None)
        club = getattr(self.app, "current_club", None)

        user_name = getattr(player, "name", "Você")
        user_pos = getattr(player, "position", "CA")
        user_ovr = getattr(player, "ovr", 68)

        # ---------------------------------------------------------------------
        # DADOS DO ELENCO (PRIORIZA O MODELO CLUBE DO APPCONTROLLER)
        # ---------------------------------------------------------------------
        if club is not None and club.elenco:
            squad = [
                {
                    "name": atleta.nome,
                    "pos": atleta.posicao,
                    "ovr": atleta.ovr,
                    "is_user": atleta.is_usuario,
                }
                for atleta in club.elenco
            ]
        else:
            squad = [
                {"name": "Rafael Costa", "pos": "GL", "ovr": 74, "is_user": False},
                {"name": "Bruno Teles", "pos": "GL", "ovr": 69, "is_user": False},
                {"name": "Igor Mendes", "pos": "ZAG", "ovr": 75, "is_user": False},
                {"name": "Caio Rocha", "pos": "ZAG", "ovr": 73, "is_user": False},
                {"name": "Thiago Lins", "pos": "ZAG", "ovr": 70, "is_user": False},
                {"name": "Lucas Prado", "pos": "LD", "ovr": 72, "is_user": False},
                {"name": "Diego Nunes", "pos": "LE", "ovr": 71, "is_user": False},
                {"name": "Mateus Pires", "pos": "VOL", "ovr": 74, "is_user": False},
                {"name": "André Souza", "pos": "VOL", "ovr": 70, "is_user": False},
                {"name": "Henrique Dias", "pos": "MC", "ovr": 75, "is_user": False},
                {"name": "Gabriel Lima", "pos": "MC", "ovr": 72, "is_user": False},
                {"name": "Vitor Alves", "pos": "MAT", "ovr": 76, "is_user": False},
                {"name": "João Pedro", "pos": "PD", "ovr": 73, "is_user": False},
                {"name": "Arthur Melo", "pos": "PE", "ovr": 74, "is_user": False},
                {"name": "Pedro Henrique", "pos": "CA", "ovr": 75, "is_user": False},
                {"name": "Davi Luiz", "pos": "CA", "ovr": 71, "is_user": False},
                {"name": user_name, "pos": user_pos, "ovr": user_ovr, "is_user": True},
            ]

        # ---------------------------------------------------------------------
        # ORDENAÇÃO DO ELENCO (POR POSIÇÃO OU POR OVR)
        # ---------------------------------------------------------------------
        pos_rank = {pos: idx for idx, pos in enumerate(self.POSITION_ORDER)}

        if self.squad_sort_mode == "OVR":
            sorted_squad = sorted(
                squad,
                key=lambda p: (-p["ovr"], pos_rank.get(p["pos"], 99)),
            )
        else:
            sorted_squad = sorted(
                squad,
                key=lambda p: (pos_rank.get(p["pos"], 99), -p["ovr"]),
            )

        # ---------------------------------------------------------------------
        # LAYOUT EM DUAS COLUNAS: ESQUERDA (ELENCO) | DIREITA (CONCORRÊNCIA)
        # ---------------------------------------------------------------------
        wrapper = tk.Frame(self.content_area, bg="#12141a")
        wrapper.pack(fill="both", expand=True)
        wrapper.grid_columnconfigure(0, weight=3)
        wrapper.grid_columnconfigure(1, weight=2)
        wrapper.grid_rowconfigure(0, weight=1)

        # === COLUNA ESQUERDA: LISTA COMPLETA DO ELENCO ===
        left_card = tk.Frame(wrapper, bg="#181c24", padx=12, pady=10)
        left_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        left_header = tk.Frame(left_card, bg="#181c24")
        left_header.pack(fill="x", pady=(0, 8))

        tk.Label(
            left_header,
            text=f"ELENCO COMPLETO ({len(sorted_squad)})",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(side="left")

        sort_label = "Ordem: Posição" if self.squad_sort_mode == "POSICAO" else "Ordem: OVR"
        tk.Button(
            left_header,
            text=sort_label,
            font=("Segoe UI", 8, "bold"),
            bg="#334155",
            fg="#f8fafc",
            activebackground="#475569",
            activeforeground="#ffffff",
            relief="flat",
            padx=8,
            pady=2,
            cursor="hand2",
            command=self._toggle_squad_sort,
        ).pack(side="right")

        # Área rolável do elenco
        canvas = tk.Canvas(left_card, bg="#181c24", highlightthickness=0)
        scrollbar = tk.Scrollbar(left_card, orient="vertical", command=canvas.yview)
        list_frame = tk.Frame(canvas, bg="#181c24")

        list_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        canvas.create_window((0, 0), window=list_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for item in sorted_squad:
            row_bg = "#1e293b" if item["is_user"] else "#181c24"
            name_fg = "#38bdf8" if item["is_user"] else "#f8fafc"
            tag_text = " (Você)" if item["is_user"] else ""

            row = tk.Frame(list_frame, bg=row_bg, padx=6, pady=4)
            row.pack(fill="x", pady=1)

            tk.Label(
                row,
                text=item["pos"],
                width=4,
                anchor="w",
                font=("Segoe UI", 9, "bold"),
                fg="#94a3b8",
                bg=row_bg,
            ).pack(side="left")

            tk.Label(
                row,
                text=f"{item['name']}{tag_text}",
                width=22,
                anchor="w",
                font=("Segoe UI", 9, "bold" if item["is_user"] else "normal"),
                fg=name_fg,
                bg=row_bg,
            ).pack(side="left", padx=(4, 8))

            tk.Label(
                row,
                text=f"OVR {item['ovr']}",
                anchor="e",
                font=("Segoe UI", 9, "bold"),
                fg="#cbd5e1",
                bg=row_bg,
            ).pack(side="right")

        # === COLUNA DIREITA: CONCORRÊNCIA NA SUA POSIÇÃO ===
        right_card = tk.Frame(wrapper, bg="#181c24", padx=12, pady=10)
        right_card.grid(row=0, column=1, sticky="nsew")

        tk.Label(
            right_card,
            text=f"CONCORRÊNCIA ({user_pos})",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w", pady=(0, 8))

        if club is not None:
            competitors = [
                {
                    "name": atleta.nome,
                    "pos": atleta.posicao,
                    "ovr": atleta.ovr,
                    "is_user": atleta.is_usuario,
                }
                for atleta in club.concorrencia_na_posicao(user_pos)
            ]
        else:
            competitors = sorted(
                [p for p in squad if p["pos"] == user_pos],
                key=lambda p: -p["ovr"],
            )

        for rank, comp in enumerate(competitors, start=1):
            row_bg = "#1e293b" if comp["is_user"] else "#141820"
            name_fg = "#38bdf8" if comp["is_user"] else "#f8fafc"
            tag_text = " (Você)" if comp["is_user"] else ""

            comp_row = tk.Frame(right_card, bg=row_bg, padx=8, pady=6)
            comp_row.pack(fill="x", pady=2)

            tk.Label(
                comp_row,
                text=f"{rank}º  {comp['name']}{tag_text}",
                font=("Segoe UI", 9, "bold" if comp["is_user"] else "normal"),
                fg=name_fg,
                bg=row_bg,
            ).pack(side="left")

            tk.Label(
                comp_row,
                text=f"{comp['ovr']}",
                font=("Segoe UI", 9, "bold"),
                fg="#f8fafc",
                bg=row_bg,
            ).pack(side="right")

    def _toggle_squad_sort(self) -> None:
        self.squad_sort_mode = "OVR" if self.squad_sort_mode == "POSICAO" else "POSICAO"
        self._render_active_submenu()

    # =========================================================================
    # SUBMENU 3: COMPETIÇÕES (PLACEHOLDER PARA PRÓXIMO PASSO)
    # =========================================================================
    # =========================================================================
    # SUBMENU 3: COMPETIÇÕES (SUBMENUS POR TORNEIO + TABELA)
    # =========================================================================
    def _build_competicoes(self) -> None:
        player = getattr(self.app, "player", None)
        user_club = getattr(player, "club", None) or "Clube Atual"

        # ---------------------------------------------------------------------
        # DADOS EXEMPLO DE COMPETIÇÕES (DEPOIS VIRÁ DO SISTEMA DE TORNEIOS)
        # ---------------------------------------------------------------------
        competitions = {
            "Campeonato Nacional": {
                "formato": "Pontos Corridos",
                "status": "Temporada em andamento",
                "tabela": [
                    {"pos": 1, "clube": "Atlético Sul", "j": 0, "v": 0, "e": 0, "d": 0, "sg": 0, "pts": 0},
                    {"pos": 2, "clube": "Real Norte", "j": 0, "v": 0, "e": 0, "d": 0, "sg": 0, "pts": 0},
                    {"pos": 3, "clube": "Rival FC", "j": 0, "v": 0, "e": 0, "d": 0, "sg": 0, "pts": 0},
                    {"pos": 4, "clube": user_club, "j": 0, "v": 0, "e": 0, "d": 0, "sg": 0, "pts": 0},
                ],
            },
            "Copa Nacional": {
                "formato": "Mata-mata / Grupos",
                "status": "Aguardando início",
                "tabela": [],
            },
        }

        comp_names = tuple(competitions.keys())
        if not hasattr(self, "active_competition") or self.active_competition not in competitions:
            self.active_competition = comp_names[0]

        # ---------------------------------------------------------------------
        # BARRA DE SUBMENUS INTERNOS DE CADA COMPETIÇÃO
        # ---------------------------------------------------------------------
        comp_bar = tk.Frame(self.content_area, bg="#141820")
        comp_bar.pack(fill="x", pady=(0, 10))

        for comp_name in comp_names:
            is_selected = comp_name == self.active_competition
            btn = tk.Button(
                comp_bar,
                text=comp_name,
                font=("Segoe UI", 9, "bold"),
                relief="flat",
                bd=0,
                padx=12,
                pady=6,
                cursor="hand2",
                bg="#1e293b" if is_selected else "#141820",
                fg="#38bdf8" if is_selected else "#94a3b8",
                activebackground="#1e293b",
                activeforeground="#f8fafc",
                command=lambda name=comp_name: self._select_competition(name),
            )
            btn.pack(side="left", padx=(0, 6))

        # ---------------------------------------------------------------------
        # PAINEL DA COMPETIÇÃO SELECIONADA (INFO + TABELA)
        # ---------------------------------------------------------------------
        current_data = competitions[self.active_competition]

        panel = tk.Frame(self.content_area, bg="#181c24", padx=14, pady=12)
        panel.pack(fill="both", expand=True)

        tk.Label(
            panel,
            text=f"{self.active_competition.upper()}  •  {current_data['formato']}",
            font=("Segoe UI", 9, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w")

        tk.Label(
            panel,
            text=f"Status: {current_data['status']}",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(2, 10))

        table_rows = current_data["tabela"]
        if not table_rows:
            tk.Label(
                panel,
                text="Tabela / chaveamento será exibido quando o torneio começar.",
                font=("Segoe UI", 9),
                fg="#cbd5e1",
                bg="#181c24",
            ).pack(anchor="w")
            return

        # Cabeçalho da tabela
        header = tk.Frame(panel, bg="#1e293b", padx=8, pady=5)
        header.pack(fill="x", pady=(0, 4))

        cols = [
            ("#", 4, "w"),
            ("CLUBE", 24, "w"),
            ("J", 3, "center"),
            ("V", 3, "center"),
            ("E", 3, "center"),
            ("D", 3, "center"),
            ("SG", 4, "center"),
            ("PTS", 4, "e"),
        ]
        for label, width, anchor in cols:
            tk.Label(
                header,
                text=label,
                width=width,
                anchor=anchor,
                font=("Segoe UI", 8, "bold"),
                fg="#38bdf8",
                bg="#1e293b",
            ).pack(side="left", padx=2)

        # Linhas da tabela
        for item in table_rows:
            is_user_club = item["clube"] == user_club
            row_bg = "#1e293b" if is_user_club else "#181c24"
            club_fg = "#38bdf8" if is_user_club else "#f8fafc"
            font_weight = "bold" if is_user_club else "normal"

            row = tk.Frame(panel, bg=row_bg, padx=8, pady=4)
            row.pack(fill="x", pady=1)

            values = [
                (f"{item['pos']}º", 4, "w", "#94a3b8", "bold"),
                (item["clube"], 24, "w", club_fg, font_weight),
                (str(item["j"]), 3, "center", "#cbd5e1", "normal"),
                (str(item["v"]), 3, "center", "#cbd5e1", "normal"),
                (str(item["e"]), 3, "center", "#cbd5e1", "normal"),
                (str(item["d"]), 3, "center", "#cbd5e1", "normal"),
                (f"{item['sg']:+d}" if item["sg"] != 0 else "0", 4, "center", "#cbd5e1", "normal"),
                (str(item["pts"]), 4, "e", "#f8fafc", "bold"),
            ]
            for val, width, anchor, fg, weight in values:
                tk.Label(
                    row,
                    text=val,
                    width=width,
                    anchor=anchor,
                    font=("Segoe UI", 9, weight),
                    fg=fg,
                    bg=row_bg,
                ).pack(side="left", padx=2)

    def _select_competition(self, competition_name: str) -> None:
        self.active_competition = competition_name
        self._render_active_submenu()

    # =========================================================================
    # SUBMENU 4: CONFIANÇA DA DIREÇÃO (PLACEHOLDER PARA PRÓXIMO PASSO)
    # =========================================================================
    # =========================================================================
    # SUBMENU 4: CONFIANÇA DA DIREÇÃO (PESSOAL, CLUBE E TREINADOR)
    # =========================================================================
    def _build_confianca_direcao(self) -> None:
        player = getattr(self.app, "player", None)
        user_pos = getattr(player, "position", "CA")

        # ---------------------------------------------------------------------
        # PARTE DO OBJETIVO PESSOAL (VARIA POR POSIÇÃO; REGRAS FINAIS DEPOIS)
        # ---------------------------------------------------------------------
        personal_card = tk.Frame(self.content_area, bg="#181c24", padx=16, pady=12)
        personal_card.pack(fill="x", pady=(0, 10))

        personal_goal = self._get_placeholder_personal_goal(user_pos)

        tk.Label(
            personal_card,
            text=f"OBJETIVO PESSOAL  •  POSIÇÃO: {user_pos}",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w")

        tk.Label(
            personal_card,
            text=personal_goal,
            font=("Segoe UI", 10, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(anchor="w", pady=(3, 2))

        tk.Label(
            personal_card,
            text="Progresso inicial: 0 / meta (placeholder para ajuste futuro)",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w")

        # ---------------------------------------------------------------------
        # PARTE DO OBJETIVO DO CLUBE (BASEADO NA MÉDIA DO ELENCO VS LIGA)
        # ---------------------------------------------------------------------
        club_goal_card = tk.Frame(self.content_area, bg="#181c24", padx=16, pady=12)
        club_goal_card.pack(fill="x", pady=(0, 10))

        # Placeholder: depois compara OVR médio do elenco com a média dos rivais na liga
        club_goal = "Terminar entre os 4 primeiros da liga"
        league_context = "Calculado com base na média do elenco vs. demais clubes (placeholder)"

        tk.Label(
            club_goal_card,
            text="OBJETIVO DO CLUBE NA TEMPORADA",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(anchor="w")

        tk.Label(
            club_goal_card,
            text=club_goal,
            font=("Segoe UI", 10, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(anchor="w", pady=(3, 2))

        tk.Label(
            club_goal_card,
            text=league_context,
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w")

        # ---------------------------------------------------------------------
        # PARTE DA CONFIANÇA DO TREINADOR (LIGADA À CHANCE DE TITULARIDADE)
        # ---------------------------------------------------------------------
        coach_card = tk.Frame(self.content_area, bg="#181c24", padx=16, pady=12)
        coach_card.pack(fill="x")

        # Mesmo valor base da barra de chance de titularidade (0 a 100)
        coach_trust = 45

        top_row = tk.Frame(coach_card, bg="#181c24")
        top_row.pack(fill="x", pady=(0, 6))

        tk.Label(
            top_row,
            text="CONFIANÇA DO TREINADOR (VÍNCULO COM TITULARIDADE)",
            font=("Segoe UI", 8, "bold"),
            fg="#38bdf8",
            bg="#181c24",
        ).pack(side="left")

        tk.Label(
            top_row,
            text=f"{coach_trust}%",
            font=("Segoe UI", 10, "bold"),
            fg="#f8fafc",
            bg="#181c24",
        ).pack(side="right")

        bar_bg = tk.Frame(coach_card, bg="#0f172a", height=14)
        bar_bg.pack(fill="x")
        bar_bg.pack_propagate(False)

        fill_ratio = max(0.0, min(1.0, coach_trust / 100.0))
        bar_color = self._get_starter_bar_color(coach_trust)

        bar_fill = tk.Frame(bar_bg, bg=bar_color)
        bar_fill.place(relx=0.0, rely=0.0, relwidth=fill_ratio, relheight=1.0)

        tk.Label(
            coach_card,
            text="Acompanha a barra de chance de ser titular (notas das últimas partidas + OVR).",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#181c24",
        ).pack(anchor="w", pady=(6, 0))

    def _get_placeholder_personal_goal(self, position: str) -> str:
        goals_by_pos = {
            "CA": "Marcar 10 gols na temporada",
            "PE": "Somar 8 participações em gol (gols + assistências)",
            "PD": "Somar 8 participações em gol (gols + assistências)",
            "MAT": "Distribuir 7 assistências na temporada",
            "MC": "Manter média de atuação acima de 6.8 na temporada",
            "VOL": "Manter média de atuação acima de 6.8 na temporada",
            "LD": "Completar 15 jogos sem comprometer defensivamente",
            "LE": "Completar 15 jogos sem comprometer defensivamente",
            "ZAG": "Completar 15 jogos sem comprometer defensivamente",
            "GL": "Manter 5 jogos sem sofrer gols (clean sheets)",
        }
        return goals_by_pos.get(position, "Ganhar espaço no elenco ao longo da temporada")