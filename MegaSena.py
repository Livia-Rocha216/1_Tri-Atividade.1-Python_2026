# Mega Sena

import random

def MegaSena():
    print("Essa é a Mega Sena! Se você acertar os 6 números, você fica bilhonário e provavelmente as pessoas vão querer te matar pra pegar o seu dinheiro!")
    print("--------------------------")

    numeros_pessoa = int(input("Digite 6 números de 1 à 60: "))
    maquina = random.sample(range(1, 61), 6)

    if (numeros_pessoa >= 61 and numeros_pessoa <= 0) or (numeros_pessoa >= 61 or numeros_pessoa <= 0):
        print("Ei! você colocou algum número que não está entre 1 e 60! Tente novamente.")