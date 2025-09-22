golongan = str(input("golongan apa anda : "))
jam_kerja = int(input("berapa jam anda kerja : "))
jam_a =(jam_kerja*10000)
jam_b =(jam_kerja*12000)
jam_c =(jam_kerja*15000)
lembur = (jam_kerja-40)*20000

if golongan == "a" :
	if jam_kerja <= 40 :
		print("gaji anda : " , jam_a)
		
	elif jam_kerja > 40 :
		print("gaji anda :", jam_a+lembur)
		
if  golongan == "b" :
	if jam_kerja <= 40 :
			print("gaji anda : " , jam_b)
			
	elif jam_kerja > 40 :
		print("gaji anda :", jam_b+lembur)
		
if golongan == "c" :
	if jam_kerja <= 40 :
			print("gaji anda : " , jam_c)
		
	elif jam_kerja > 40 :
		print("gaji anda :", jam_c+lembur)