class Hero:
    Energi=100
    def _init_(self,value_name, value_power):
        self.name=value_name
        self._power=value_power
    
    def set_health(self,value_health):
        if isinstance(value_health,int ):
         self.__health=value_health
        else :
            print("value error !!")
        
    def get_health(self):
        return self.__health
    
    def menyerang(self,obj_hero):
        
        print(f"{self.name} menyerang {obj_hero.name}")
        obj_hero.kurang_health(self)
        
    def kurang_health(self,):
        print(f"Health dari {self.name} tersisa {self.health}")
        
    def tampilkan_data(self):
        print(f"Nama : {self.name}")
        print(f"Power : {self._power}")
        print(f"Health : {self.__health}")
class Fighter(Hero):
    def __init__(self,value_name,value_power,value_damage):
        Hero._init_(self,value_name,value_power)
        self.damage=value_damage
    def tampilkan_data(self):
        print(f"Nama : {self.name}")
        print(f"Power : {self._power}")
        print(f"Health : {self.get_health()}")
rex=Fighter("rex",100,15)
donn=Fighter("donn",100,15)
donn.set_health(150)
donn.tampilkan_data()