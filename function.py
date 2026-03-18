import sys

def newMission(list):
    print("CADASTRAR MISSÃO".center(50, "-"))

    nave = input("Nome da nave: ").strip().capitalize().replace(" ", "-")
    destino = input("Destino: ").strip().title()
    tripulantes = int(input("Nº de tripulantes: "))
    combustivel = float(input("Combustível disponível [litros]: "))
    duracao = int(input("Duração da missão [dias]: "))
    
    mission = {
        "ship": nave,
        "destination": destino,
        "crew": tripulantes,                                 
        "fuel": combustivel,
        "duration": duracao
    }
    list.append(mission)
    print("\nMissão cadastrada com sucesso!")
    print("".center(50, "-"))

def listMissions(list):
    print("MISSÕES CADASTRADAS".center(50, "-"))

    if len(list) == 0:
        print("Nenhuma missão cadastrada.")
        print("".center(50, "-"))

    else:
        for i, mission in enumerate(list, start=1):
            print(f"\n Missão {i}".upper())           
            print(f"Nave: {mission["ship"]}")
            print(f"Destino: {mission["destination"]}")
            print(f"Tripulantes: {mission["crew"]}")
            print(f"Combustível: {mission["fuel"]}L")
            print(f"Duração: {mission["duration"]} dias")
    print("")
    print("".center(50, "-"))

def simulateLaunch(list):
    print("SIMULAR LANÇAMENTO".center(50, "-"))

    if len(list) == 0:
        print("Nenhuma missão cadastrada.")
        return
    
    for i, mission in enumerate(list, start=1):
        print(f"Missão {i}: [ {mission["ship"]}, Destino: {mission["destination"]} ]")
    c = int(input("\nEscolha a missão [número]: "))
 
    if c > 0 and c <=  len(list):
        simulate = list[c - 1]
        consumo = (mission["crew"] * 500) + ((mission["duration"] * mission["crew"]) * 100)

        print(f"\nSimulando a missão {simulate["ship"]}")
        print(f"Combustível necessário: {consumo}L")
        print(f"Combustível disponível: {simulate["fuel"]}L")
    
        if simulate["fuel"] >= consumo:
            print(f"\nA missão {simulate["ship"]} está autorizada")
            print("".center(50, "-"))
        else:
            print("\nO combustível é insuficiente.")
            print("".center(50, "-"))
    else:
        print(f"\nMissão nº{c} não existe")
        print("".center(50, "-"))

     
def exitSystem():
    print("Saindo do sistema...")
    print(" ".center(50, "-"))
    sys.exit(0)
        