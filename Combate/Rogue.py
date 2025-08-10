from Character import Character 
class Rogue(Character):
    def __init__(self, hp, base_damage, parry_prob, crit_prob, nombre):
        super().__init__(hp, base_damage, parry_prob, crit_prob, nombre)
        self.veneno_turns = 0
        self.cuchillo_turns = 0
        self.crit_prob_base = self.crit_prob
        self.danio_base = self.base_damage

    def habilidadUno(self):  
        if self.habilidad1:
            self.habilidad1 = False
            self.cuchillo_turns = 1
            print(f"{self.nombre} Sacó un cuchillo!")
            self.crit_prob = 1

    def habilidadDos(self): 
        if self.veneno_turns == 0:
            self.veneno_turns = 5
            self.base_damage= self.danio_base
            self.base_damage += self.base_damage*2
            self.crit_prob = 1
            print(f"{self.nombre} aplica veneno! Daño por tiempo aumentado")

    def accionDeTurno(self):
        if self.veneno_turns == 0:
            self.habilidad2 = True
        else:
            self.habilidad2 = False

    def nombreHabilidad1(self):
        return " Sacar Cuchillo - Ataque con daño critico 100% un solo uso y doble de daño, en el ataque normal"


    def nombreHabilidad2(self):
        return " Veneno Mortal - Aplica veneno que hace 20% de daño base por 5 turnos usando ataque normal"
    
    def attack(self, other):
        if self.cuchillo_turns==0:
            self.crit_prob = self.crit_prob_base
            self.habilidad1 = True
        else:
            print("CUCHILLO ACTIVADO! tu ataque base hace daño del 100% y doble de daño")

            self.cuchillo_turns-=1

        if self.veneno_turns == 0:
            self.base_damage = self.danio_base
            self.habilidad2 = True
        else:
            self.veneno_turns-=1

        return super().attack(other)