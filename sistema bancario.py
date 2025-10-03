menu = """
--- Menu ---
d - Deposito
e - Extrato
s - Saque (max 3)
v - Verificar saldo da conta
f - Finalizar programa
--------------
"""

saldo = 0
extrato = []


def Opcoes():

    global saldo, extrato
    contsaq = 0

    while True:
     print(f"{menu}")
     opcao = str(input("Qual operacao deseja realizar: "))
   
     if opcao == 'd' or opcao == 'D':
      if contsaq > 3:
       print("Limite de saques excedidos!")
      else:
       deposito = float(input("Digite o valor a ser depositado: R$ "))
       if deposito > 0:
        saldo += deposito
        extrato.append(f"Deposito: +R${deposito:.2f}")
        contsaq + 1 
       else: 
        print("Valor inválido, digite novamente")


     elif opcao == 's' or opcao == 'S':
        saque = float(input("Digite o valor a ser sacado: R$ "))
        if saque > 500:
            print("Limite de saque excedido, digite novamente.")
        elif saldo < saque:
            print("Saldo insuficiente")
        else:
           saldo -= saque
           extrato.append(f"Saque: -R${saque:.2f}")
           print(f"Saldo após saque: R${saldo:.2f}")

            
     elif opcao == 'v' or opcao == 'V':
       print(f"Saldo da conta: R${saldo:.2f}")

     elif opcao == 'f' or opcao == 'F':
        print("Programa finalizado!")
        break
      
     elif opcao == 'e' or opcao == 'E':
        print("\n--- Extrato --- ")
        if extrato:
           for ext in extrato:
              print(ext)   
     else:
       print("Opção inválida, digite novamente")

Opcoes()