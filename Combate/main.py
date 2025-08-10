from Character import Character
import random as rd
from Rogue import Rogue
from Wizard import Wizard
from Tank import Tank
from Paladin import Paladin

# rogue = Rogue(100,10,0.1,0.4,"")
# tank = Wizard(500,8,0.3,0.1,"")
# wizard = Tank(300,4,0.1,0.4,"")
# paladin = Paladin(500,4,0.3,0.05,"")
s_personajes = set(["rogue", "wizard", "tank", "paladin"])


def crearPersonaje(nombre,personaje):
    if personaje == "rogue":
        return crearRogue(nombre)
    elif personaje == "wizard":
        return crearWizard(nombre)
    elif personaje == "tank":
        return crearTank(nombre)
    elif personaje == "paladin":
        return crearPaladin(nombre)

        
def crearRogue(nombre):
    return Rogue(100,30,0.1,0.4,nombre)

def crearWizard(nombre):
    return Wizard(500,23,0.3,0.1,nombre)

def crearTank(nombre):
    return Tank(300,15,0.1,0.4,nombre)

def crearPaladin(nombre):
    return Paladin(500,15,0.3,0.05,nombre)


def imprimiJugadores(jugadores,jugador):
    print( "──────────────────────────────────────────────────────────────────────────")
    print(f"|   {jugador.nombre.upper()}! ESCOGE A QUIEN ATACAR                       ")
    # print(f"|                                                                        |")
    for contrincante in jugadores:
        if contrincante != jugador:
            print(f"|────────────────────────────────────────────────────────────────────────|")
            print(f"|     💀 {contrincante.nombre} → 💗 Vida: {contrincante.hp}                                           ")
            print(f"|                                                                        |")
    print( "──────────────────────────────────────────────────────────────────────────")


def juego(jugadores):
    n_turns = int(input("Ingrese número de turnos: "))
    termiar_juego = False
    # print(jugadores)
    while not termiar_juego  and n_turns>0:
        for jugador in jugadores:
            enemigoSeleccionado = False
            while not enemigoSeleccionado :
                imprimiJugadores(jugadores,jugador)          
                enemigo = input(": ")
                if enemigo == jugador.nombre:
                    print("Elige a un enemigo!")
                    continue
                for contrincante in jugadores:
                    if contrincante.nombre == enemigo.lower():
                        enemigoSeleccionado = True
                        jugador.turno(contrincante)
                        # jugador.attack(contrincante)
                if not enemigoSeleccionado:
                    print("Ese enemigo no existe!")

            input(  "──────────────────────────────────────────────────────────────────────────"+"\n"
                    "       ⚔️ Presiona cualquier tecla para continuar la pelea ⚔️                   "+"\n"
                    "──────────────────────────────────────────────────────────────────────────"+"\n")
        n_turns = n_turns-1


def iniciar_Juego():
    n_jugadores = int(input("Número de jugadores: "))
    jugadores = escogerPersonajes(n_jugadores) 
    juego(jugadores)    
                    
    

def escogerPersonajes(n:int):
    temp = n
    orden_personajes = []
    while temp>0:
        personaje = input("Escoge un personaje [Rogue, Wizard, Paladin, Tank]: ")
        if personaje.lower() in s_personajes: 
            nombre = input("→ Ingresa el nombre de tu personaje: ")
            print()
            p = crearPersonaje(nombre,personaje.lower())
            orden_personajes.append([rd.randint(1,100),p ])
            temp-=1
        else: 
            print("Escoge uno de los personajes disponibles [Rogue, Wizard, Paladin, Tank]... ")

    orden_personajes.sort(reverse=True)
    jugadores = []
    for personaje in orden_personajes:
        jugadores.append(personaje[1])

    return jugadores


iniciar_Juego()

    





