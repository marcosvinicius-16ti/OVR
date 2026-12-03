import tkinter as tk
from typing import TYPE_CHECKING

from models import ClubProposal

if TYPE_CHECKING:
    from interface.app_controller import AppController


class ProposalsScreens:
    def __init__(self, app: "AppController") -> None:
        self.app = app

    def show_pre_career(self) -> None:
        self.app.clear_window()
        player = self.app.player
        assert player is not None

        frame = tk.Frame(self.app.root, bg="#12141a", padx=30, pady=24)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text=f"{player.name}  •  {player.position}",
            font=("Segoe UI", 20, "bold"),
            fg="#f8fafc",
            bg="#12141a",
        ).pack()

        tk.Label(
            frame,
            text=f"Função: {player.role}   |   OVR: {player.overall}",
            font=("Segoe UI", 12, "bold"),
            fg="#38bdf8",
            bg="#12141a",
        ).pack(pady=(6, 4))

        tk.Label(
            frame,
            text="Clube: Sem clube ainda",
            font=("Segoe UI", 11, "bold"),
            fg="#94a3b8",
            bg="#12141a",
        ).pack(pady=(0, 16))

        attrs_box = tk.Frame(frame, bg="#1e293b", padx=20, pady=14)
        attrs_box.pack(pady=(0, 20))

        for attr, val in player.attributes.items():
            tk.Label(
                attrs_box,
                text=f"{attr}: {val}",
                font=("Consolas", 11, "bold"),
                fg="#e2e8f0",
                bg="#1e293b",
            ).pack(anchor="w", pady=2)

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
            command=self.show_proposals,
        ).pack()

    def show_proposals(self) -> None:
        self.app.clear_window()
        player = self.app.player
        assert player is not None

        frame = tk.Frame(self.app.root, bg="#12141a", padx=30, pady=24)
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

        for proposal in self.app.current_proposals:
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
                command=lambda p=proposal: self._accept_proposal(p),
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
            command=self.show_death_scare,
        ).pack()

    def _accept_proposal(self, proposal: ClubProposal) -> None:
        assert self.app.player is not None
        self.app.player.club = proposal.name
        self.app.current_proposals = []
        self.app.show_game_screen()

    def show_death_scare(self) -> None:
        assert self.app.player is not None
        self.app.player.is_alive = False
        self.app.clear_window()

        frame = tk.Frame(self.app.root, bg="#12141a", padx=30, pady=24)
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
            text=(
                f"{self.app.player.name} ficou indeciso sem assinar com nenhum clube "
                "e tropeçou na chuteira na saída do CT.\n(Era só um sustinho!)"
            ),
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
            command=self.app.show_welcome_screen,
        ).pack()