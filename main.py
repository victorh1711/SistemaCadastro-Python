import function
quests = []; 

def menu():
  while True:
    print("1- Cadastrar missão")
    print("2- Listar as missões")
    print("3- Simular lançamento")
    print("0- Sair do programa\n")  
    e = input("digite sua escolha")

    if e == "1":
     function.cadastrarmissao(quests)
    
    elif e == "2":
     function.listQuests(quests)

    elif e == "3":
     function.simulateLaunch(quests)

    elif e == "4":
     function.exitSystem()
     break
    
    new = input("Gostaria de executar outra ação? [sim/nao]")
    if new.lower() in ["sim", "s"]:
     menu()

    else:
      function.exitSystem()
      break 
  
menu()
         