from Celular import Celular
from Pessoa import Pessoa
c1= Celular('Apple', 'Iphone 17')
c2= Celular('Samsung', 'Note S20')
print('Bateria c1 antes do uso:', c1.bateria)
print('c1:', c1.marca)
print('c2:', c2.bateria)
c1.usar()
c1.usar()
print('Bateria c1 dps do uso:', c1.bateria)


p1= Pessoa('Juca')

print('Dinheiro[p1]', p1.dinheiro)
p1.trabalhar()
p1.trabalhar()
p1.gastar()
print('Dinheiro[p1]', p1.dinheiro)