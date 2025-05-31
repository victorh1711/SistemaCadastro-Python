
from functio import*
import time
missao=[]; 

print("Olá, seja bem-vindo ao nosso sistema:");
def menu():
     time.sleep(0.5)
     while True:
       print('escolha algum das opções abaixo:');
       time.sleep(0.3)
       print("1.Cadastrar missão.");
       time.sleep(0.3)
       print('2.Listar as missões.');
       time.sleep(0.3)
       print('3.Simular lançamento.');
       time.sleep(0.3)
       print('4.Sair.'); 
       time.sleep(0.2)

       opcao=input('Digite sua escolha:')
       if opcao=="1":
        time.sleep(0.4)
        cadastrarmissao(missao);
       elif opcao=="2":
        time.sleep(0.4)
        listarmissoes(missao);
       elif opcao=="3":
        time.sleep(0.4)
        simularlancamento(missao);

       elif opcao=="4":
        time.sleep(0.2)
        print('Saindo do sistema...');
        break
       time.sleep(0.3)
       novo=input('Gostaria de executar outra ação?(sim/nao)')
       if novo == 'sim':
        time.sleep(0.2)
        menu()
       else:
         novo=='nao'
         print('saindo do sistema...')
         break #permite sair do loop while digitando nao
menu()
         