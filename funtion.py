def hitung_diskon(harga,persen) :
    
      return harga*(persen/100),harga-harga*(persen/100)
harga=float(input("berapa harga barang : "))
diskon_ , harga_sesudah_diskon=hitung_diskon(harga,5)
print("harga yang di diskon: ", diskon_)
print ("harga  barang sesudah dikon: ", harga_sesudah_diskon)