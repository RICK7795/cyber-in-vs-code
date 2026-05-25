lista = []
j = 0

while j < 3 :
    numero = int(input('digite sua idade  :'))
    hospedeiro = input('digite o nome do hospedeiro  :')
    lw = [hospedeiro, numero]
    lista.append(lw)
    lw = []
    j += 1

print(lista)

a = input('voce deseja remover algum nome  :').upper()
if a == 'SIM':
    h = input('digite o neme que deseja remover  :')
    for i in lista:
        if (i[0] == h):
            lista.remove(i)
            print(lista)
else:
    print(' legal')