nome = input('Digite seu nome: ')
salario = float(input('Digite seu salário: '))
perc = float(input('Digite o valor do bônus: '))

bonus = 1000 + salario * ((perc/100) + 1)

print(f'\nOlá {nome}!\nSeu salário atual: {salario}\nSeu bônus: {bonus}')