class Hero: 
    energi=100 #Atribut Class
    def __init__(self,value_name,value_power,value_health,value_type,value_physical_attack):
        self.name=value_name   #atribut instance /objek
        self.power=value_power
        self.health=value_health
        self.type=value_type
        self.physical_attack=value_physical_attack
        print(f"hero {self.name} dibuat dengan type {self.type}")
        
    def menyerang(self,x) : #method
        print(f"{self.name} menyerang {x.name}")
        x.kurang_health(self)

    def kurang_health(self,x): #method
        self.health =self.health-x.physical_attack
        print(f"health dari {self.name} tersisa {self.health}")
    
        if (self.health) == 0 :
            print(f"{x.name} menang dari {self.name}")


zilong=Hero("zilong",100,100,"fighter",20)  #objek
ishaqq=Hero("ishaqq",100,100,"mage,tank",25) #objek
zilong.menyerang(ishaqq)
ishaqq.menyerang(zilong)
zilong.menyerang(ishaqq)
ishaqq.menyerang(zilong)
ishaqq.menyerang(zilong)
ishaqq.menyerang(zilong)
