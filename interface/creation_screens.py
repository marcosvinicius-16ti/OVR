import tkinter as tk
from tkinter import messagebox
from typing import TYPE_CHECKING

from models import ATTRIBUTES, POSITIONS, calculate_overall

if TYPE_CHECKING:
    from interface.app_controller import AppController


class CreationScreens:
    def __init__(self, app: "AppController") -> None:
        self.app = app
        self.name_entry: tk.Entry
        self.position_var: tk.StringVar
        self.live_ovr_label: tk.Label
        self.points_left_label: tk.Label
        self.attr_value_labels: dict[str, tk.Label] = {}
        self.minus_buttons: dict[str, tk.Button] = {}
        self.plus_buttons: dict[str, tk.Button] = {}

    def show_welcome(self) -> None:
        self.app.clear_window()

        frame = tk.Frame(self.app.root, bg="#12141a")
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
            command=self.show_name_position,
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
            command=self.show_settings,
        ).pack(side="left", padx=8)

    def show_settings(self) -> None:
        self.app.clear_window()

        frame = tk.Frame(self.app.root, bg="#12141a")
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
            command=self.show_welcome,
        ).pack()

    def show_name_position(self) -> None:
        self.app.clear_window()

        frame = tk.Frame(self.app.root, bg="#12141a")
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
        self.name_entry.insert(0, self.app.player_name)
        self.name_entry.pack(pady=(0, 24), ipady=6)

        tk.Label(
            frame,
            text="Posição",
            font=("Segoe UI", 14, "bold"),
            fg="#e2e8f0",
            bg="#12141a",
        ).pack(pady=(0, 10))

        self.position_var = tk.StringVar(value=self.app.player_position)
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
            command=self._go_to_attributes,
        ).pack()

    def _go_to_attributes(self) -> None:
        typed_name = self.name_entry.get().strip()
        if not typed_name:
            messagebox.showwarning("Atenção", "Digite o nome do seu jogador.")
            return

        self.app.prepare_attributes(typed_name, self.position_var.get())
        self.show_attributes()

    def show_attributes(self) -> None:
        self.app.clear_window()
        self.attr_value_labels.clear()
        self.minus_buttons.clear()
        self.plus_buttons.clear()

        container = tk.Frame(self.app.root, bg="#12141a", padx=40, pady=24)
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
                command=lambda a=attr: self._change_attribute(a, -1),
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
                command=lambda a=attr: self._change_attribute(a, 1),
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
            command=self._confirm_creation,
        ).pack()

        self._refresh_attributes_ui()

    def _change_attribute(self, attr: str, delta: int) -> None:
        current_val = self.app.current_attributes[attr]
        base_val = self.app.base_attributes[attr]

        if delta > 0 and self.app.remaining_points > 0:
            self.app.current_attributes[attr] = current_val + 1
            self.app.remaining_points -= 1
        elif delta < 0 and current_val > base_val:
            self.app.current_attributes[attr] = current_val - 1
            self.app.remaining_points += 1

        self._refresh_attributes_ui()

    def _refresh_attributes_ui(self) -> None:
        ovr = calculate_overall(self.app.current_attributes)
        self.live_ovr_label.config(text=f"OVR: {ovr}")
        self.points_left_label.config(
            text=f"Pontos restantes: {self.app.remaining_points}"
        )

        for attr in ATTRIBUTES:
            val = self.app.current_attributes[attr]
            base_val = self.app.base_attributes[attr]
            self.attr_value_labels[attr].config(text=str(val))
            self.minus_buttons[attr].config(
                state="normal" if val > base_val else "disabled"
            )
            self.plus_buttons[attr].config(
                state="normal" if self.app.remaining_points > 0 else "disabled"
            )

    def _confirm_creation(self) -> None:
        self.app.finalize_player_creation()
        self.app.show_game_screen()