nilai_matematika = float(input("berapa nilai matematika anda : "))
nilai_bahasa_indonesia = float(input("berapa nilai bahasa indonesia anda : "))
nilai_bahasa_inggris = float(input("berapa nilai ingris anda : "))
nilai_all2 =nilai_matematika+nilai_bahasa_inggris+nilai_bahasa_indonesia
nilai_all = nilai_all2/3
	
if nilai_matematika < 65 : 
		print("anda tidak lulus")
		
elif nilai_all < 70 :
		print("anda tidak lulus")
		
elif nilai_matematika and nilai_bahasa_indonesia and nilai_bahasa_inggris > 60 :
	print("anda lulus")