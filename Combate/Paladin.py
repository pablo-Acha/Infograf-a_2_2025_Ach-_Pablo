from Character import Character 
class Paladin(Character):
    def __init__(self, hp, base_damage, parry_prob, crit_prob, nombre):
        super().__init__(hp, base_damage, parry_prob, crit_prob, nombre)
        self.turnosEscudo = 0
        self.base_damage_def = base_damage
        self.turn_sagrado = 0
        self.parry_prob_def = parry_prob


    def habilidadUno(self):  
        if self.habilidad1:
            self.turnosEscudo = 4
            self.parry_prob = 0.9
            self.habilidad1 = False
            print(f"{self.nombre} activa Escudo Divino! Aumenta parry al 90%")

    def habilidadDos(self):  
        if self.habilidad2:
            self.habilidad2 = False
            self.turn_sagrado = 4
            self.hp += self.hp//2
            print(f"{self.nombre} usa Golpe Sagrado! Cura 50% de HP")
            
    def accionDeTurno(self):
        if self.turnosEscudo>2:
            self.turnosEscudo-=1
        elif self.turnosEscudo >0:
            self.parry_prob = self.parry_prob_def
            self.turnosEscudo-=1
        else:
            self.habilidad1 = True
        
        if self.turn_sagrado >0:
            self.turn_sagrado -=1
        else:
            self.habilidad1 = True
            

    def attack(self, other):
        if self.turn_sagrado >2:
            self.base_damage *=2
        else:
            self.base_damage = self.base_damage_def

        return super().attack(other)

        
    def nombreHabilidad1(self):
        return " Escudo Divino - Aumenta probabilidad de parry al 90% por 2 turnos"


    def nombreHabilidad2(self):
        return " Golpe Sagrado - Ataque que hace 200% de daño y cura 50% del daño infligido en el siguiente ataque normal"