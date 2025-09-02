nome = input('Digite seu nome: ')
idade = int(input('Digite sua idade: '))

if idade >= 18:
    cargo = input('Digite o cargo desejado: ')
    print(nome, idade, cargo)
else:
    print('Sinto muito, voce nao pode se candidatar ainda!')
    print(nome, idade)


with open("base_dados.csv", "a") as arquivo:
    arquivo.write(f"Funcionario(a): {nome}.\n")