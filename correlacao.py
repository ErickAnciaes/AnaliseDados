import matplotlib.pyplot as plt
x = [1,2,3,4,5,6,7,8,9,10]
y = [2,4,5,7,8,9,11,12,14,15] # aumenta junto com x
plt.scatter(x, y, color='blue')
plt.title("Exemplo de correlação positiva")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()

import matplotlib.pyplot as plt
x = [1,2,3,4,5,6,7,8,9,10]
y = [20,18,16,15,14,12,10,9,7,5] # diminui conforme x aumenta
plt.scatter(x, y, color='red')
plt.title("Exemplo de correlação negativa")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()

import random
import matplotlib.pyplot as plt
x = list(range(1,11))
y = [random.randint(1,10) for _ in range(10)] # valores aleatórios
plt.scatter(x, y, color='green')
plt.title("Exemplo sem correlação")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()