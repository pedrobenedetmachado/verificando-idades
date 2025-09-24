from datetime import date
atual = date.today().year
totmaior = 0
totmenor = 0
for c in range (1, 8):
    nasc = int(input(f'que ano a {c} nasceu?'))
    idade = atual - nasc
    if idade >= 21:
        totmaior += 1
    if idade < 21:
        totmenor += 1
print('=-' * 20)
print(f'ao todo tivemos {totmaior} maiores de idade')
print(f'e {totmenor} menores de idade')