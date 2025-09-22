import customtkinter as ctk

class Kalkulator(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Alpheratz of the Star")
        self.geometry("380x520")
        ctk.set_appearance_mode("dark")  # dark mode biar lebih keren
        ctk.set_default_color_theme("dark-blue")

        self.exp = ""
        self.current = "0"

        # Layar kalkulator
        self.display = ctk.CTkLabel(self, text=self.current, anchor="e",
                                    font=("Segoe UI", 32, "bold"),
                                    height=100, width=320, corner_radius=10,
                                    fg_color=("#1f2937"))
        self.display.pack(padx=10, pady=20, fill="x")

        # Frame tombol
        frame = ctk.CTkFrame(self, corner_radius=15)
        frame.pack(expand=True, fill="both", padx=10, pady=10)

        # Tombol kalkulator
        btns = [
            ["CE", "C", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            [".", "0", ",", "="]
        ]

        for r, row in enumerate(btns):
            frame.grid_rowconfigure(r, weight=1)
            for c, char in enumerate(row):
                frame.grid_columnconfigure(c, weight=1)
                btn = ctk.CTkButton(frame, text=char, font=("Segoe UI", 20, "bold"),
                                    corner_radius=10,
                                    fg_color="#374151" if char not in ["/","*","-","+","="] else "#f59e0b",
                                    text_color="white" if char not in ["/","*","-","+","="] else "black",
                                    command=lambda ch=char: self.on_click(ch))
                btn.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")

    def refresh(self):
        self.display.configure(text=self.current)

    def on_click(self, char):
        if char == "CE":
            self.exp = ""
            self.current = "0"
        elif char == "C":
            self.current = self.current[:-1] if len(self.current) > 1 else "0"
        elif char == "%":
            try:
                self.current = str(float(self.current)/100)
            except:
                self.current = "Error"
        elif char == "=":
            try:
                self.exp += self.current
                self.current = str(eval(self.exp))
                self.exp = ""
            except:
                self.current = "Error"
                self.exp = ""
        elif char in ["/","*","-","+"]:
            self.exp += self.current + char
            self.current = "0"
        else:  # angka atau .
            if self.current == "0" and char != ".":
                self.current = char
            else:
                self.current += char
        self.refresh()

if __name__== "__main__":
    app = Kalkulator()
    app.mainloop()