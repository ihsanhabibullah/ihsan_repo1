import tkinter as tk
import csv 
import os
import datetime
from tkinter import messagebox

class biodata_siswa(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Biodata siswa")
        self.geometry("490x500")

        tk.Label(self,text="Biodata",font=("arial",16,"bold"), justify=tk.CENTER).grid(row=0,column=0,sticky="nsew",padx=5,pady=5, columnspan=3)

        tk.Label(self, text="Nama", font=("arial", 14)).grid(row=1,column=0, sticky="w", padx=5, pady=5)
        self.entery_nama=tk.Entry(self, width=30, font=("arial", 14))
        self.entery_nama.grid(row=1, column=1, sticky="w", padx=5, pady=5)

        tk.Label(self, text="Nisn", font=("arial", 14)).grid(row=2,column=0, sticky="w", padx=5, pady=5)
        self.entery_nisn=tk.Entry(self, width=30, font=("arial", 14))
        self.entery_nisn.grid(row=2, column=1, sticky="w", padx=5, pady=5)

        tk.Label(self, text="No hp", font=("arial", 14)).grid(row=3,column=0, sticky="w", padx=5, pady=5)
        self.entery_nohp=tk.Entry(self, width=30, font=("arial", 14))
        self.entery_nohp.grid(row=3, column=1, sticky="w", padx=5, pady=5)

        tk.Label(self, text="alamat", font=("arial", 14)).grid(row=4,column=0, sticky="w", padx=5, pady=5)
        self.entery_alamat=tk.Text(self, font=("arial,14"), wrap="word", width=30, height=10)
        self.entery_alamat.grid(row=4, column=1, sticky="w", padx=5, pady=5)

        # tk.Label(self, text="Alamat", font=("arial", 14)).grid(row=4,column=0, sticky="w", padx=5, pady=5)
        # self.entery_alamat=tk.Text(self, font=("arial,14"), wrap="word", width=30, height=10)
        # self.entery_alamat.grid(row=4, column=1, sticky="w", padx=5, pady=5)

        tk.btn_submid=tk.Button(self, text="Simpan", font=("arial", 14), command=self.simpan_data)
        tk.btn_submid.grid(row=5, column=1, sticky="nsew", padx=5, pady=5)

        self.csv_file="biodata_siswa.csv"

        if not os.path.exists(self.csv_file):
            with open(self.csv_file, mode="w", newline="") as file :
                writer=csv.writer(file)
                writer.writerow(["Nama", "Nisn", "No hp", "Alamat"])

    def simpan_data(self):
        Nama=self.entery_nama.get()
        nisn=self.entery_nisn
        nohp=self.entery_nohp
        alamat=self.entery_alamat

        if not Nama or not nisn or not nohp or not alamat:
            messagebox.showwarning("Peringatan", "Seluruh Data Harus Diisi")
            return

        with open(self.csv_file, mode="a", newline="") as file :
            writer=csv.writer(file)
            writer.writerow([Nama,nisn,nohp,alamat])

        self.entery_nama.delete(0, tk.END)
        self.entery_nisn.delete(0, tk.END)
        self.entery_nohp.delete(0, tk.END)
        self.entery_alamat.delete("1.0", tk.END)

if __name__== "__main__":
    app = biodata_siswa()
    app.mainloop()