import function
missionList = []; 

def menu():
  while True:
    print("1- Cadastrar missão")
    print("2- Listar as missões")
    print("3- Simular lançamento")
    print("0- Sair do programa\n")  
    e = input("digite sua escolha: ")

    if e == "1":
     function.newMission(missionList)
    
    elif e == "2":
     function.listMissions(missionList)

    elif e == "3":
     function.simulateLaunch(missionList)

    elif e == "0":
     function.exitSystem()
     break
    
menu()         