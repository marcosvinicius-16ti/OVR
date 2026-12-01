import tkinter as tk
from tkinter import messagebox

from models import (
    ATTRIBUTES,
    POSITIONS,
    ClubProposal,
    Player,
    calculate_overall,
    generate_base_attributes,
    generate_initial_proposals,
)


class OVRSimulatorWindow:
    INITIAL_POINTS = 10

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("OVR Simulator")
        self.root.geometry("760x560")
        self.root.resizable(False, False)
        self.root.configure(bg="#12141a")

        self.player_name: str = ""
        self.player_position: str = "CA"
        self.base_attributes: dict[str, int] = {}
        self.current_attributes: dict[str, int] = {}
        self.remaining_points: int = self.INITIAL_POINTS
        self.player: Player | None = None
        self.current_proposals: list[ClubProposal] = []

        self.show_welcome_screen()

    def clear_window(self) -> None:
        for widget in self.root.winfo_children():
            widget.destroy()

    # ---------------- TELA INICIAL ----------------
    def show_welcome_screen(self) -> None:
        self.clear_window()

        frame = tk.Frame(self.root, bg="#12141a")
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            frame,
            text="BEM VINDO",
            font=("Segoe UI", 28, "bold"),
            fg="#38bdf8",
            bg="#12141a",
        ).pack(pady=(0, 24))

        buttons_row = tk.Frame(frame, bg="#12141a")
        buttons_row.pack()

        tk.Button(
            buttons_row,
            text="JOGAR",
            font=("Segoe UI", 11, "bold"),
            bg="#10b981",
            fg="#052e16",
            activebackground="#059669",
            activeforeground="#ffffff",
            relief="flat",
            width=16,
            pady=10,
            cursor="hand2",
            command=self.show_name_position_screen,
        ).pack(side="left", padx=8)

        tk.Button(
            buttons_row,
            text="CONFIGURAÇÕES",
            font=("Segoe UI", 11, "bold"),
            bg="#334155",
            fg="#f8fafc",
            activebackground="#475569",
            activeforeground="#ffffff",
            relief="flat",
            width=16,
            pady=10,
            cursor="hand2",
            command=self.show_settings_placeholder,
        ).pack(side="left", padx=8)

    def show_settings_placeholder(self) -> None:
        self.clear_window()

        frame = tk.Frame(self.root, bg="#12141a")
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            frame,
            text="CONFIGURAÇÕES",
            font=("Segoe UI", 22, "bold"),
            fg="#f8fafc",
            bg="#12141a",
        ).pack(pady=(0, 12))

        tk.Label(
            frame,
            text="Opções em breve.",
            font=("Segoe UI", 11),
            fg="#94a3b8",
            bg="#12141a",
        ).pack(pady=(0, 24))

        tk.Button(
            frame,
            text="VOLTAR",
            font=("Segoe UI", 10, "bold"),
            bg="#334155",
            fg="#f8fafc",
            relief="flat",
            width=16,
            pady=8,
            cursor="hand2",
            command=self.show_welcome_screen,
        ).pack()

    # ---------------- TELA 1: NOME E POSIÇÃO ----------------
    def show_name_position_screen(self) -> None:
        self.clear_window()

        frame = tk.Frame(self.root, bg="#12141a")
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            frame,
            text="Insira o nome do seu jogador",
            font=("Segoe UI", 16, "bold"),
            fg="#f8fafc",
            bg="#12141a",
        ).pack(pady=(0, 10))

        self.name_entry = tk.Entry(
            frame,
            font=("Segoe UI", 12),
            width=28,
            bg="#1e293b",
            fg="#f8fafc",
            insertbackground="#f8fafc",
            relief="flat",
            justify="center",
        )
        self.name_entry.pack(pady=(0, 24), ipady=6)

        tk.Label(
            frame,
            text="Posição",
            font=("Segoe UI", 14, "bold"),
            fg="#e2e8f0",
            bg="#12141a",
        ).pack(pady=(0, 10))

        self.position_var = tk.StringVar(value=self.player_position)
        pos_row = tk.Frame(frame, bg="#12141a")
        pos_row.pack(pady=(0, 28))

        for pos in POSITIONS:
            tk.Radiobutton(
                pos_row,
                text=pos,
                variable=self.position_var,
                value=pos,
                font=("Segoe UI", 11, "bold"),
                fg="#f8fafc",
                bg="#1e293b",
                selectcolor="#0284c7",
                activebackground="#1e293b",
                activeforeground="#f8fafc",
                indicatoron=False,
                width=7,
                pady=8,
                relief="flat",
                cursor="hand2",
            ).pack(side="left", padx=6)

        tk.Button(
            frame,
            text="AVANÇAR",
            font=("Segoe UI", 11, "bold"),
            bg="#10b981",
            fg="#052e16",
            activebackground="#059669",
            activeforeground="#ffffff",
            relief="flat",
            width=20,
            pady=8,
            cursor="hand2",
            command=self.go_to_attributes_screen,
        ).pack()

    def go_to_attributes_screen(self) -> None:
        typed_name = self.name_entry.get().strip()
        if not typed_name:
            messagebox.showwarning("Atenção", "Digite o nome do seu jogador.")
            return

        self.player_name = typed_name
        self.player_position = self.position_var.get()
        self.base_attributes = generate_base_attributes(self.player_position)
        self.current_attributes = dict(self.base_attributes)
        self.remaining_points = self.INITIAL_POINTS

        self.show_attributes_screen()

    # ---------------- TELA 2: DISTRIBUIÇÃO DE ATRIBUTOS ----------------
    def show_attributes_screen(self) -> None:
        self.clear_window()

        container = tk.Frame(self.root, bg="#12141a", padx=40, pady=24)
        container.pack(fill="both", expand=True)

        self.live_ovr_label = tk.Label(
            container,
            text="",
            font=("Segoe UI", 22, "bold"),
            fg="#38bdf8",
            bg="#12141a",
        )
        self.live_ovr_label.pack()

        self.points_left_label = tk.Label(
            container,
            text="",
            font=("Segoe UI", 11, "bold"),
            fg="#fbbf24",
            bg="#12141a",
        )
        self.points_left_label.pack(pady=(2, 16))

        rows_frame = tk.Frame(container, bg="#12141a")
        rows_frame.pack(pady=(0, 20))

        self.attr_value_labels: dict[str, tk.Label] = {}
        self.minus_buttons: dict[str, tk.Button] = {}
        self.plus_buttons: dict[str, tk.Button] = {}

        for idx, attr in enumerate(ATTRIBUTES):
            row = tk.Frame(rows_frame, bg="#1e293b", padx=14, pady=6)
            row.grid(row=idx, column=0, sticky="ew", pady=3)

            tk.Label(
                row,
                text=attr,
                font=("Segoe UI", 11, "bold"),
                fg="#f8fafc",
                bg="#1e293b",
                width=14,
                anchor="w",
            ).pack(side="left")

            minus_btn = tk.Button(
                row,
                text="-",
                font=("Segoe UI", 11, "bold"),
                bg="#334155",
                fg="#f8fafc",
                relief="flat",
                width=3,
                cursor="hand2",
                command=lambda a=attr: self.change_attribute(a, -1),
            )
            minus_btn.pack(side="left", padx=(10, 6))
            self.minus_buttons[attr] = minus_btn

            val_label = tk.Label(
                row,
                text="",
                font=("Consolas", 12, "bold"),
                fg="#38bdf8",
                bg="#1e293b",
                width=4,
            )
            val_label.pack(side="left", padx=4)
            self.attr_value_labels[attr] = val_label

            plus_btn = tk.Button(
                row,
                text="+",
                font=("Segoe UI", 11, "bold"),
                bg="#334155",
                fg="#f8fafc",
                relief="flat",
                width=3,
                cursor="hand2",
                command=lambda a=attr: self.change_attribute(a, 1),
            )
            plus_btn.pack(side="left", padx=(6, 0))
            self.plus_buttons[attr] = plus_btn

        tk.Button(
            container,
            text="CONFIRMAR E ENTRAR",
            font=("Segoe UI", 11, "bold"),
            bg="#10b981",
            fg="#052e16",
            activebackground="#059669",
            activeforeground="#ffffff",
            relief="flat",
            width=24,
            pady=8,
            cursor="hand2",
            command=self.confirm_creation,
        ).pack()

        self.refresh_attributes_ui()

    def change_attribute(self, attr: str, delta: int) -> None:
        current_val = self.current_attributes[attr]
        base_val = self.base_attributes[attr]

        if delta > 0:
            if self.remaining_points <= 0:
                return
            self.current_attributes[attr] = current_val + 1
            self.remaining_points -= 1
        elif delta < 0:
            if current_val <= base_val:
                return
            self.current_attributes[attr] = current_val - 1
            self.remaining_points += 1

        self.refresh_attributes_ui()

    def refresh_attributes_ui(self) -> None:
        ovr = calculate_overall(self.current_attributes)
        self.live_ovr_label.config(text=f"OVR: {ovr}")
        self.points_left_label.config(text=f"Pontos restantes: {self.remaining_points}")

        for attr in ATTRIBUTES:
            val = self.current_attributes[attr]
            base_val = self.base_attributes[attr]
            self.attr_value_labels[attr].config(text=str(val))
            self.minus_buttons[attr].config(
                state="normal" if val > base_val else "disabled"
            )
            self.plus_buttons[attr].config(
                state="normal" if self.remaining_points > 0 else "disabled"
            )

    def confirm_creation(self) -> None:
        self.player = Player(
            name=self.player_name,
            position=self.player_position,
            attributes=dict(self.current_attributes),
        )
        self.current_proposals = generate_initial_proposals()
        self.show_game_screen()

    # ---------------- TELA DO JOGADOR ----------------
    def show_game_screen(self) -> None:
        self.clear_window()
        assert self.player is not None

        frame = tk.Frame(self.root, bg="#12141a", padx=30, pady=24)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text=f"{self.player.name}  •  {self.player.position}",
            font=("Segoe UI", 20, "bold"),
            fg="#f8fafc",
            bg="#12141a",
        ).pack()

        tk.Label(
            frame,
            text=f"Função: {self.player.role}   |   OVR: {self.player.overall}",
            font=("Segoe UI", 12, "bold"),
            fg="#38bdf8",
            bg="#12141a",
        ).pack(pady=(6, 4))

        club_text = self.player.club if self.player.club else "Sem clube ainda"
        tk.Label(
            frame,
            text=f"Clube: {club_text}",
            font=("Segoe UI", 11, "bold"),
            fg="#fbbf24" if self.player.club else "#94a3b8",
            bg="#12141a",
        ).pack(pady=(0, 16))

        attrs_box = tk.Frame(frame, bg="#1e293b", padx=20, pady=14)
        attrs_box.pack(pady=(0, 20))

        for attr, val in self.player.attributes.items():
            tk.Label(
                attrs_box,
                text=f"{attr}: {val}",
                font=("Consolas", 11, "bold"),
                fg="#e2e8f0",
                bg="#1e293b",
            ).pack(anchor="w", pady=2)

        if not self.player.club:
            tk.Button(
                frame,
                text="VER PROPOSTAS",
                font=("Segoe UI", 11, "bold"),
                bg="#10b981",
                fg="#052e16",
                activebackground="#059669",
                activeforeground="#ffffff",
                relief="flat",
                width=22,
                pady=9,
                cursor="hand2",
                command=self.show_proposals_screen,
            ).pack()

    # ---------------- TELA DE PROPOSTAS INICIAIS ----------------
    def show_proposals_screen(self) -> None:
        self.clear_window()
        assert self.player is not None

        frame = tk.Frame(self.root, bg="#12141a", padx=30, pady=24)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text="PROPOSTAS INICIAIS",
            font=("Segoe UI", 22, "bold"),
            fg="#38bdf8",
            bg="#12141a",
        ).pack(pady=(0, 6))

        tk.Label(
            frame,
            text="Escolha um clube para começar sua carreira:",
            font=("Segoe UI", 11),
            fg="#cbd5e1",
            bg="#12141a",
        ).pack(pady=(0, 20))

        cards_row = tk.Frame(frame, bg="#12141a")
        cards_row.pack(pady=(0, 24))

        for proposal in self.current_proposals:
            card = tk.Frame(cards_row, bg="#1e293b", padx=20, pady=16, width=290)
            card.pack(side="left", padx=10)

            tier_color = "#10b981" if proposal.tier == "Fraco" else "#f59e0b"

            tk.Label(
                card,
                text=proposal.name,
                font=("Segoe UI", 15, "bold"),
                fg="#f8fafc",
                bg="#1e293b",
            ).pack()

            tk.Label(
                card,
                text=f"Nível: {proposal.tier}",
                font=("Segoe UI", 10, "bold"),
                fg=tier_color,
                bg="#1e293b",
            ).pack(pady=(4, 8))

            tk.Label(
                card,
                text=proposal.playtime_hint,
                font=("Segoe UI", 10),
                fg="#cbd5e1",
                bg="#1e293b",
                wraplength=240,
                justify="center",
            ).pack(pady=(0, 14))

            tk.Button(
                card,
                text="ACEITAR PROPOSTA",
                font=("Segoe UI", 10, "bold"),
                bg="#10b981",
                fg="#052e16",
                activebackground="#059669",
                activeforeground="#ffffff",
                relief="flat",
                width=20,
                pady=7,
                cursor="hand2",
                command=lambda p=proposal: self.accept_proposal(p),
            ).pack()

        tk.Button(
            frame,
            text="NÃO ASSINAR NENHUMA",
            font=("Segoe UI", 10, "bold"),
            bg="#7f1d1d",
            fg="#fef2f2",
            activebackground="#991b1b",
            activeforeground="#ffffff",
            relief="flat",
            width=24,
            pady=8,
            cursor="hand2",
            command=self.trigger_death_scare,
        ).pack()

    def accept_proposal(self, proposal: ClubProposal) -> None:
        assert self.player is not None
        self.player.club = proposal.name
        self.current_proposals = []
        self.show_game_screen()

    def trigger_death_scare(self) -> None:
        assert self.player is not None
        self.player.is_alive = False
        self.clear_window()

        frame = tk.Frame(self.root, bg="#12141a", padx=30, pady=24)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            frame,
            text="SEU JOGADOR MORREU!",
            font=("Segoe UI", 24, "bold"),
            fg="#ef4444",
            bg="#12141a",
        ).pack(pady=(0, 12))

        tk.Label(
            frame,
            text=f"{self.player.name} ficou indeciso sem assinar com nenhum clube e tropeçou na chuteira na saída do CT.\n(Era só um sustinho!)",
            font=("Segoe UI", 11),
            fg="#e2e8f0",
            bg="#12141a",
            justify="center",
        ).pack(pady=(0, 24))

        tk.Button(
            frame,
            text="VOLTAR AO INÍCIO",
            font=("Segoe UI", 10, "bold"),
            bg="#334155",
            fg="#f8fafc",
            relief="flat",
            width=20,
            pady=8,
            cursor="hand2",
            command=self.show_welcome_screen,
        ).pack()


if __name__ == "__main__":
    root = tk.Tk()
    OVRSimulatorWindow(root)
    root.mainloop()