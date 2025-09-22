import tkinter as tk

def click(tombol):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(tombol))

def hitung():
    try:
        result = eval(entry.get()) 
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def clear():
    entry.delete(0, tk.END)

root = tk.Tk()
root.title("Kalkulator Sederhana")

entry = tk.Entry(root, width=20, font=("Arial", 18), borderwidth=5, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, pady=10)

tombol_list = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

for (teks, baris, kolom) in tombol_list:
    if teks == "=":
        btn = tk.Button(root, text=teks, width=5, height=2, font=("Arial", 14), 
                        command=hitung)
    else:
        btn = tk.Button(root, text=teks, width=5, height=2, font=("Arial", 14), 
                        command=lambda t=teks: click(t))
    btn.grid(row=baris, column=kolom, padx=5, pady=5)

# Tombol clear
btn_clear = tk.Button(root, text="C", width=5, height=2, font=("Arial", 14), 
                      command=clear, fg="red")
btn_clear.grid(row=5, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

# Jalankan aplikasi
root.mainloop()