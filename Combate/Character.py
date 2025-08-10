import random as rd
class Character:
    def __init__(self, hp: int, base_damage: int, parry_prob: float, crit_prob:float, nombre):
        self.hp = hp
        self.base_damage = base_damage
        self.parry_prob = parry_prob
        self.crit_prob = crit_prob
        self.nombre = nombre
        self.habilidad1 = True
        self.habilidad2 = True
    
    def attack(self, other):
        damage = self.base_damage * 2 if rd.random()<= self.crit_prob else self.base_damage
        other.hurt(damage)
        print(f"{self.nombre} atacó a {other.nombre} con {damage} daño")


    def hurt(self,damage: int):
        damage_taken = 0 if rd.random()<= self.parry_prob else damage
        self.hp -= damage_taken         
        print(f"{self.nombre} recibio daño {damage_taken}, vida actual: {self.hp}")

    def setNombre(self,nombre):
        self.nombre = nombre

    def accionDeTurno(self):
        pass

    def __str__(self):
        return self.nombre

    def habilidadUno(self):
        pass

    def habilidadDos(self):
        pass

    def nombreHabilidad1(self):
        pass

    def nombreHabilidad2(self):
        pass

    
    def turno(self,other):
        self.accionDeTurno()
        print( "──────────────────────────────────────────────────────────────────────────")
        print( "|     SELECCIONA LA ACCION QUE QUIERES HACER CON TU ENEMIGO                |")
        print( "──────────────────────────────────────────────────────────────────────────")
        print( "|                                                                          |")
        print(f"|   1.- {self.nombreHabilidad1()} → {" habilitado 🟢 " if self.habilidad1 else "no habilitado 🔴 "}  ")
        print( "|                                                                          |")
        print(f"|   2.- {self.nombreHabilidad2()} → {"habilitado 🟢 " if self.habilidad2 else "no habilitado 🔴 "}  ")
        print( "|                                                                          |")
        print(f"|   3.- Ataque normal                                                       ")
        print( "|                                                                          |")
        print( "──────────────────────────────────────────────────────────────────────────")
        opcionEscogida = False
        num = 0
        while not opcionEscogida:
            num = int(input("Selecciona una opcion [1,2,3]: "))
            if num>0 or num<3:
                if num == 1 and not self.habilidad1:
                    print("La habilidad 1 no esta disponible, escoge otra opcion..", end ="\n \n")
                    continue
                elif num == 2 and not self.habilidad2:
                    print("La habilidad 2 no esta disponible, escoge otra opcion..", end ="\n \n")
                    continue
                opcionEscogida = True
            else:
                print("escoge una de las opciones[1,2,3]...")

        if num == 1:
            self.habilidadUno()
        elif num == 2:
            self.habilidadDos()
        else: 
            self.attack(other)
        # return num

