class mamalia:
    berekor = 1

    def __init__(self,value_name,value_kulit,value_warna,value_lapar,value_asi):
        self.name=value_name
        self.kulit=value_kulit
        self.warna=value_warna
        self.lapar=value_lapar
        self.asi=value_asi
    def menyusui(self,obj_mamalia):
        print(f"{self.name} menyusui {obj_mamalia.name}")
        obj_mamalia.kenyang(self)
    def kenyang(self,obj_mamalia):
        self.lapar=self.lapar-obj_mamalia.asi
        print(f"lapar dari {self.name} masih {self.lapar}")
        if (self.lapar) == 0 :
            print(f"wiwiwi ,{self.name} sudah kenyang")
        elif (self.lapar) < 0 :
            print(f"wiwiwi ,{self.name} sudah tidak sanggup ")
kucing=mamalia("si oyen","berbulu rontok","orange",10,2)
hamster=mamalia("sumbul","berbulu lebat", "coklat",18,1)

susu=int(input("masukan berapa kali menyusui: "))
while susu > 0 :
    print(kucing.menyusui(hamster))
    susu-=1
