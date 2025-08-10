from Character import Character 
class Tank(Character):
    def __init__(self, hp, base_damage, parry_prob, crit_prob, nombre):
        super().__init__(hp, base_damage, parry_prob, crit_prob, nombre)
        self.defensive_stance_turns = 0
        self.taunt_active = False
        self.taunt_turns = 0
        self.max_hp = hp  
        self.parry_prob_def = parry_prob

    def habilidadUno(self):  
        if self.habilidad1:
            self.habilidad1 = False
            self.parry_prob += self.parry_prob *0.3
            self.defensive_stance_turns = 3
            print(f"{self.nombre} adopta una postura defensiva! Parry aumentado y refleja daño por 3 turnos.")

    def habilidadDos(self): 
        if self.habilidad2:
            self.habilidad2 = False
            bonus_hp = int(self.max_hp * 0.3)

            self.hp += bonus_hp
            self.taunt_turns = 2
            print(f"{self.nombre} activa Piel de Piedra! HP aumentado en 30%")
    
    def accionDeTurno(self):
        if self.defensive_stance_turns <=0:
            self.parry_prob = self.parry_prob_def 
            self.habilidad1 = True
        
        if self.taunt_turns >0:
            self.taunt_turns-=1
        else:
            self.habilidad2 = True
        
            

    def nombreHabilidad1(self):
        return " Refuerzo Defensivo - Parry aumentado un 30% por tres turnos"


    def nombreHabilidad2(self):
        return " Piel de Piedra - HP máximo aumentado en 30%"