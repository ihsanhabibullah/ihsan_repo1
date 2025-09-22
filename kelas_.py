class Buku:
    JumlahHalaman=100
    def __init__(self,judul,pengarang,penerbit):
        self.judul=judul
        self.pengarang=pengarang
        self.penerbit=penerbit

    def membaca(self,pembaca):
        print(f"{pembaca} membaca buku {self.judul}")
    
    def data_buku(self):
        print (f"Judul: {self.judul}")
        print (f"Pengarang: {self.pengarang}")
        print (f"Penerbit: {self.penerbit}")

    def get_judul(self):
        return self.judul
    
    def get_penerbit(self):
        return self.penerbit
    
    def menampilkan(self):
        print (f"{self.judul} memiliki jumlah halaman {Buku.JumlahHalaman-10}")

buku1=Buku("Membelah Lautan", "Ainun","SMKN1 Karang Baru")
buku1.menampilkan()