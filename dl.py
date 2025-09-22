import tkinter as tk
import csv 
import os
import datetime
from tkinter import messagebox

class Buku_Tamu(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Buku Tamu")
        self.geometry("490x400")

        tk.Label(self,text="Buku Tamu",font=("arial",16,"bold"), justify=tk.CENTER).grid(row=0,column=0,sticky="nsew",padx=5,pady=5, columnspan=3)

        tk.Label(self, text="Nama", font=("arial", 14)).grid(row=1,column=0, sticky="w", padx=5, pady=5)
        self.entery_nama=tk.Entry(self, width=30, font=("arial", 14))
        self.entery_nama.grid(row=1, column=1, sticky="w", padx=5, pady=5)

        tk.Label(self, text="Asal Instansi", font=("arial", 14)).grid(row=2,column=0, sticky="w", padx=5, pady=5)
        self.entery_Asal_Instansi=tk.Entry(self, width=30, font=("arial", 14))
        self.entery_Asal_Instansi.grid(row=2, column=1, sticky="w", padx=5, pady=5)

        tk.Label(self, text="Tujuan", font=("arial", 14)).grid(row=3,column=0, sticky="w", padx=5, pady=5)
        self.entery_Tujuan=tk.Text(self, font=("arial,14"), wrap="word", width=30, height=10)
        self.entery_Tujuan.grid(row=3, column=1, sticky="w", padx=5, pady=5)

        tk.btn_submid=tk.Button(self, text="Simpan", font=("arial", 14), command=self.simpan_data)
        tk.btn_submid.grid(row=4, column=1, sticky="nsew", padx=5, pady=5)

        self.csv_file="buku_tamu.csv"

        if not os.path.exists(self.csv_file):
            with open(self.csv_file, mode="w", newline="") as file :
                writer=csv.writer(file)
                writer.writerow(["Nama", "Tanggal", "Jam", "Asal_Instansi", "Tujuan"])

    def simpan_data(self):
        Nama=self.entery_nama.get()
        Asal_Instansi=self.entery_Asal_Instansi
        Tujuan=self.entery_Tujuan.get("1.0", tk.END)

        if not Nama or not Asal_Instansi or not Tujuan:
            messagebox.showwarning("Peringatan", "Seluruh Data Harus Diisi")
            return

        Tanggal=datetime.date.today()
        Jam=datetime.datetime.now().strftime("%H,%M,%S")

        with open(self.csv_file, mode="a", newline="") as file :
            writer=csv.writer(file)
            writer.writerow([Nama,Tanggal,Jam,Asal_Instansi,Tujuan])

        self.entery_nama.delete(0, tk.END)
        self.entery_Asal_Instansi.delete(0, tk.END)
        self.entery_Tujuan.delete("1.0", tk.END)

if __name__== "__main__":
    app = Buku_Tamu()
    app.mainloop()