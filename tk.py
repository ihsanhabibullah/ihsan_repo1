import tkinter as tk
import datetime
import os 
import csv 
from tkinter import messagebox
class buku_tamu(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("buku tamu")
        self.geometry("490x300")
        

        tk.Label(self,text="buku tamu ",font=("arial",20,"bold"),justify=tk.CENTER).grid(row=0,column=0, sticky="nswe",padx=5,pady=5, columnspan=3)


        tk.Label(self,text=f"Nama : ",font=("arial",20,"bold") ).grid(row=1,column=0, sticky="w",padx=5,pady=5)
        self.entry_nama=tk.Entry(self, width=30 , font=("arial",14))
        self.entry_nama.grid(row=1,column=1, sticky="w",padx=5,pady=5)

        tk.Label(self,text=f"asal instansi ",font=("arial",20,"bold") ).grid(row=2,column=0, sticky="w",padx=5,pady=5)
        self.entry_asal=tk.Entry(self, width= 30 , font=("arial",14) )
        self.entry_asal.grid(row=2,column=1, sticky="w",padx=5,pady=5)

        tk.Label(self,text=f"Tujuan ",font=("arial",20,"bold") ).grid(row=3,column=0, sticky="w",padx=5,pady=5)
        self.entry_tujuan=tk.Text(self,font=("arial",14), wrap="word", width=30, height=10)
        self.entry_tujuan.grid(row=3,column=1, sticky="w",padx=5,pady=5)

        self.btn_submit=tk.Button(self, text="simpan", font=("arial", 14), command=self.simpan_data)
        self.btn_submit.grid(row=4,column=1, sticky="nsew",padx=5,pady=5)

        self.csv_file="buku_tamu.csv"

        if not os.path.exists(self.csv_file):
            with open(self.csv_file, mode="w", newline="") as file :
                writer=csv.writer(file)
                writer.writerow(["Nama","Tanggal","jam","asal instansi",""])
    def simpan_data(self): 
        nama=self.entry_nama.get()
        asal_instansi=self.entry_asal.get()
        tujuan=self.entry_tujuan.get("1.0",tk.END)
        
        if not nama or not asal_instansi or not tujuan :
            messagebox.showwarning("peringatan","seluruh data harus diisi")
            return
        
        tanggal=datetime.date.today()
        jam=datetime.datetime.now().strftime( "%H : %M : %5 :")

        with open(self.csv_file, mode="a", newline="") as file :
            writer=csv.writer(file)
            writer.writerow([nama,tanggal,jam,asal_instansi,tujuan])
        self.entry_nama.delete(0,tk.END)
        self.entry_asal.delete(0,tk.END)
        self.entry_tujuan.delete("1.0",tk.END)


if __name__ =="__main__":
    app = buku_tamu()
    app.mainloop()
    