import colorama
from colorama import Fore, Style
colorama.init(autoreset=True) 

# diárias lista 
DIARIAS = {
    1: {1: 20.00, 2: 28.00, 3: 35.00, 4: 42.00, 5: 48.00, 6: 53.00}, # diaria 1
    2: {1: 25.00, 2: 34.00, 3: 42.00, 4: 50.00, 5: 57.00, 6: 63.00}  # diaria 2
}

def exibir_titulo():

    print(Fore.BLUE + Style.BRIGHT + "=" * 60)
    print(Fore.CYAN + "BEM-VINDO AO SISTEMA DE RESERVAS DO HOTEL BOA VISTA")
    print(Fore.BLUE + "=" * 60 + Style.RESET_ALL)

def realizar_reserva():
        
    print(Fore.GREEN + "\nSISTEMA RESERVA HOTEL BOA VISTA" + Style.RESET_ALL)
    
    # entrada simples
    nome = input("Digite o nome completo do cliente: ")
    
    
    while True:
        try:
            tipo_apartamento = input("-> Qual o tipo de apartamento desejado (1 ou 2)? ")
            tipo_apartamento = int(tipo_apartamento)
            if tipo_apartamento in DIARIAS:
                break
            else:
                print(Fore.RED + "Tipo de apartamento inválido. Por favor, escolha 1 ou 2.")
        except ValueError:
            print(Fore.RED + "Entrada inválida. Digite apenas o número (1 ou 2).")

    while True:
        try:
            qnt_pessoas_str = input("-> Quantas pessoas farão a hospedagem (máximo 6)? ")
            qnt_pessoas = int(qnt_pessoas_str)
            if 1 <= qnt_pessoas <= 6:
                break
            else:
                print(Fore.RED + "O número máximo é de 6 pessoas. Digite novamente")
        except ValueError:
            print(Fore.RED + "Entrada inválida. Digite um número inteiro.")

    # válidação da quantidades
    while True:
        try:
            qnt_dias = input("-> Por quantos dias será a estadia (máximo 7 dias)? ")
            qnt_dias = int(qnt_dias)
            if 1 <= qnt_dias <= 7:
                break
            else:
                print(Fore.RED + "O limite máximo de permanência é de 7 dias. Digite novamente")
        except ValueError:
            print(Fore.RED + "Entrada inválida. Digite um número inteiro.")

    # cálculo do total 
    
    # Pega a diária por pessoa com base nas entradas
    diaria_por_pessoa = DIARIAS[tipo_apartamento][qnt_pessoas]

    # Cálculo Final: Dias * Diária/Pessoa * Qtd. Pessoas (O mais assertivo)
    total = qnt_dias * diaria_por_pessoa * qnt_pessoas
    
    # 3. Saída em Formato de Relatório (Requisito 3)

    print(Fore.BLUE + "\n" + "=" * 60)
    print(Fore.YELLOW + Style.BRIGHT + "          RELATÓRIO DE CÁLCULO DE RESERVA          ")
    print(Fore.BLUE + "=" * 60)
    
    # Detalhes da Reserva
    print(f"{Style.BRIGHT}CLIENTE:{Style.RESET_ALL} {nome}")
    print(f"{Style.BRIGHT}APARTAMENTO:{Style.RESET_ALL} Tipo {tipo_apartamento}")
    print(f"{Style.BRIGHT}OCUPANTES:{Style.RESET_ALL} {qnt_pessoas} pessoa(s)")
    print(f"{Style.BRIGHT}PERÍODO:{Style.RESET_ALL} {qnt_dias} dia(s)")
    print("-" * 60)
    
    # resumo por pessoa
    print(f"Diária (por pessoa): {Fore.MAGENTA}R$ {diaria_por_pessoa:.2f}{Style.RESET_ALL}")
    
    # valor total 
    print(Fore.GREEN + Style.BRIGHT + f"VALOR TOTAL DA ESTADIA: R$ {total:.2f}")
    print(Fore.BLUE + "=" * 60 + Style.RESET_ALL)

exibir_titulo()

# repetição
while True:
    realizar_reserva()
    
    print("\n" + Style.BRIGHT + Fore.YELLOW + "----------------------------------------")
    continuar = input("Deseja fazer uma nova simulação? (S/N): ").lower()
    print("----------------------------------------" + Style.RESET_ALL)
    
    if continuar != 's':
        break

print(Fore.BLUE + "\nObrigado por utilizar o Sistema de Reservas. Volte sempre!")