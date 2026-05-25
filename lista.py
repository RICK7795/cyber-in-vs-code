#lista = []
#l1 = [1, 'ola']
#l2 = [2, 'nao']

#lista.append(l1)
#lista.append(l2)
#print(lista[1])

lista = [[1, 'banana'], [2, 'maça'], [3, 'laranja']]

selct = int(input('selecione uma fruta  :'))

for i in lista:
    if (i[0] == selct):
        print(i[1])
