from Character import Character 
class Wizard(Character):
    def __init__(self, hp, base_damage, parry_prob, crit_prob, nombre):
        super().__init__(hp, base_damage, parry_prob, crit_prob, nombre)
        self.empodaramiento_turns = 0
        self.aura_turns = 0
        self.hp_max = hp

    def habilidadUno(self):
        if self.habilidad1:
            self.habilidad1 = False
            self.empodaramiento_turns = 3
            print(f"{self.nombre} activa Empoderamiento Arcano! Daño aumentado por 3 turnos")

    def habilidadDos(self): 
        if self.habilidad2:
            self.habilidad2 = False
            self.aura_turns = 4
            print(f"{self.nombre} activa Aura Curativa! Sanando por 4 turnos")   

    def attack(self, other):
        temp  = self.base_damage
        if self.empodaramiento_turns>0:
            self.empodaramiento_turns -=1
            self.base_damage +=0.3
        else:
            self.habilidad1 = True
        super().attack(other)
        self.base_damage = temp

    def accionDeTurno(self):
        if self.aura_turns >0:
            self.hp += self.hp_max*0.1
            self.aura_turns-=1
        else:
            self.habilidad2 = True


    def nombreHabilidad1(self):
        return " Empoderamiento Arcano - Aumenta el daño base en 50% por 3 turnos"


    def nombreHabilidad2(self):
        return " Aura Curativa - Te curas durante 4 turnos"
         