"""
Static Calculator - GUI Version
================================
A tkinter-based GUI calculator that mimics a real static calculator.
Supports: Addition, Subtraction, Multiplication, Division, Modulus, Power
"""

import tkinter as tk
from tkinter import font as tkfont


# ── Core arithmetic functions ──────────────────────────────────────────────────

def add(a, b):       return a + b
def subtract(a, b):  return a - b
def multiply(a, b):  return a * b
def divide(a, b):    return "Error: Div by 0" if b == 0 else a / b
def modulus(a, b):   return "Error: Mod by 0" if b == 0 else a % b
def power(a, b):     return a ** b


# ── Calculator GUI ─────────────────────────────────────────────────────────────

class CalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Static Calculator")
        self.resizable(False, False)
        self.configure(bg="#1e1e2e")

        # State
        self._expression = ""   # full expression string shown in top label
        self._current    = ""   # number being typed
        self._operator   = None
        self._operand1   = None
        self._just_evaluated = False

        self._build_ui()

    # ── UI construction ────────────────────────────────────────────────────────

    def _build_ui(self):
        PAD = 12

        # ── Display ────────────────────────────────────────────────────────────
        display_frame = tk.Frame(self, bg="#1e1e2e", padx=PAD, pady=PAD)
        display_frame.pack(fill="x")

        # Expression label (small, top)
        self._expr_var = tk.StringVar(value="")
        expr_label = tk.Label(
            display_frame,
            textvariable=self._expr_var,
            bg="#1e1e2e", fg="#888aaa",
            font=("Consolas", 13),
            anchor="e", justify="right",
            width=22
        )
        expr_label.pack(fill="x")

        # Main result label (large, bottom)
        self._display_var = tk.StringVar(value="0")
        display_label = tk.Label(
            display_frame,
            textvariable=self._display_var,
            bg="#1e1e2e", fg="#cdd6f4",
            font=("Consolas", 36, "bold"),
            anchor="e", justify="right",
            width=14
        )
        display_label.pack(fill="x")

        # Separator
        tk.Frame(self, bg="#45475a", height=2).pack(fill="x")

        # ── Button grid ────────────────────────────────────────────────────────
        btn_frame = tk.Frame(self, bg="#1e1e2e", padx=PAD, pady=PAD)
        btn_frame.pack()

        # Button layout: (label, row, col, colspan, style)
        # styles: 'num', 'op', 'eq', 'fn', 'clear'
        buttons = [
            # Row 0 – function row
            ("C",   0, 0, 1, "clear"),
            ("±",   0, 1, 1, "fn"),
            ("%",   0, 2, 1, "fn"),
            ("÷",   0, 3, 1, "op"),
            # Row 1
            ("7",   1, 0, 1, "num"),
            ("8",   1, 1, 1, "num"),
            ("9",   1, 2, 1, "num"),
            ("×",   1, 3, 1, "op"),
            # Row 2
            ("4",   2, 0, 1, "num"),
            ("5",   2, 1, 1, "num"),
            ("6",   2, 2, 1, "num"),
            ("−",   2, 3, 1, "op"),
            # Row 3
            ("1",   3, 0, 1, "num"),
            ("2",   3, 1, 1, "num"),
            ("3",   3, 2, 1, "num"),
            ("+",   3, 3, 1, "op"),
            # Row 4
            ("xʸ",  4, 0, 1, "fn"),
            ("0",   4, 1, 1, "num"),
            (".",   4, 2, 1, "num"),
            ("=",   4, 3, 1, "eq"),
        ]

        # Colour palette
        colours = {
            "num":   ("#313244", "#cdd6f4", "#45475a"),   # bg, fg, hover
            "op":    ("#f38ba8", "#1e1e2e", "#eb6f92"),
            "eq":    ("#a6e3a1", "#1e1e2e", "#40a02b"),
            "fn":    ("#585b70", "#cdd6f4", "#6c7086"),
            "clear": ("#f38ba8", "#1e1e2e", "#eb6f92"),
        }

        BTN_W, BTN_H = 5, 2

        for (label, row, col, span, style) in buttons:
            bg, fg, hover = colours[style]
            btn = tk.Button(
                btn_frame,
                text=label,
                width=BTN_W * span,
                height=BTN_H,
                bg=bg, fg=fg,
                activebackground=hover,
                activeforeground=fg,
                font=("Consolas", 16, "bold"),
                relief="flat",
                cursor="hand2",
                command=lambda l=label: self._on_button(l)
            )
            btn.grid(row=row, column=col, columnspan=span,
                     padx=4, pady=4, sticky="nsew")

            # Hover effect
            btn.bind("<Enter>", lambda e, b=btn, h=hover: b.config(bg=h))
            btn.bind("<Leave>", lambda e, b=btn, c=bg:    b.config(bg=c))

        # Keyboard bindings
        self.bind("<Key>", self._on_key)

    # ── Button / key handler ───────────────────────────────────────────────────

    def _on_button(self, label: str):
        if label.isdigit() or label == ".":
            self._input_digit(label)
        elif label in ("+", "−", "×", "÷", "xʸ", "%"):
            self._input_operator(label)
        elif label == "=":
            self._evaluate()
        elif label == "C":
            self._clear()
        elif label == "±":
            self._negate()

    def _on_key(self, event):
        key = event.char
        mapping = {
            "+": "+", "-": "−", "*": "×", "/": "÷",
            "^": "xʸ", "%": "%", "=": "=", "\r": "=",
            "\x08": "C",   # Backspace → clear
        }
        if key.isdigit() or key == ".":
            self._input_digit(key)
        elif key in mapping:
            self._on_button(mapping[key])

    # ── Logic ──────────────────────────────────────────────────────────────────

    def _input_digit(self, digit: str):
        if self._just_evaluated:
            self._current = ""
            self._just_evaluated = False

        # Prevent multiple dots
        if digit == "." and "." in self._current:
            return

        self._current += digit
        self._display_var.set(self._current)

    def _input_operator(self, op: str):
        # If there's a pending operation, chain it
        if self._operand1 is not None and self._current:
            self._evaluate(chain=True)

        if self._current:
            self._operand1 = float(self._current)
        elif self._operand1 is None:
            return

        self._operator = op
        self._expr_var.set(f"{self._fmt(self._operand1)} {op}")
        self._current = ""
        self._just_evaluated = False

    def _evaluate(self, chain: bool = False):
        if self._operand1 is None or self._operator is None:
            return
        if not self._current:
            return

        b = float(self._current)
        a = self._operand1

        op_map = {
            "+":   add,
            "−":   subtract,
            "×":   multiply,
            "÷":   divide,
            "%":   modulus,
            "xʸ":  power,
        }

        result = op_map[self._operator](a, b)

        # Update expression label
        self._expr_var.set(f"{self._fmt(a)} {self._operator} {self._fmt(b)} =")

        if isinstance(result, str):          # error message
            self._display_var.set(result)
            self._current = ""
        else:
            display = self._fmt(result)
            self._display_var.set(display)
            self._current = str(result) if not chain else display

        if not chain:
            self._operand1 = None
            self._operator = None
            self._just_evaluated = True
        else:
            self._operand1 = result

    def _clear(self):
        self._expression = ""
        self._current    = ""
        self._operator   = None
        self._operand1   = None
        self._just_evaluated = False
        self._display_var.set("0")
        self._expr_var.set("")

    def _negate(self):
        if self._current and self._current not in ("", "0"):
            if self._current.startswith("-"):
                self._current = self._current[1:]
            else:
                self._current = "-" + self._current
            self._display_var.set(self._current)

    # ── Helpers ────────────────────────────────────────────────────────────────

    @staticmethod
    def _fmt(value) -> str:
        """Format a float: drop .0 for whole numbers, limit decimals."""
        if isinstance(value, float):
            if value == int(value) and abs(value) < 1e15:
                return str(int(value))
            return f"{value:.10g}"
        return str(value)


# ── Entry point ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = CalculatorApp()
    app.mainloop()
