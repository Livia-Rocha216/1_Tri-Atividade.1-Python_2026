# JoKenPo
import random

def jokenpo():
  while True:
    user = input("Escolha Pedra, Papel ou Tesoura. ")
    maquina = random.choice(['Pedra', 'Papel', 'Tesoura'])
    if user == "Papel" and maquina == "Tesoura":
      print("Eu escolhi Tesoura. Você escolheu Papel. Eu ganhei!")
      break
    elif user == "Pedra" and maquina == "Papel":
      print("Eu escolhi Papel. Você escolheu Pedra. Eu ganhei!")
      break
    elif user == "Tesoura" and maquina == "Pedra":
      print("Eu escolhi Pedra. Você escolheu Tesoura. Eu ganhei!")
      break
    elif user == "Tesoura" and maquina == "Papel":
      print("Eu escolhi Papel. Você escolheu Tesoura. Você ganhou!")
      break
    elif user == "Papel" and maquina == "Pedra":
      print("Eu escolhi Pedra. Você escolheu Papel. Você ganhou!")
      break
    elif user == "Pedra" and maquina == "Tesoura":
      print("Eu escolhi Tesoura. Você escolheu Pedra. Você ganhou!")
      break
    elif user == maquina:
      print(f"Eu escolhi {maquina}. Você escolheu {user}. Houve um empate!")
      break
    else:
      print("Escolha inválida!")

jokenpo()

# vc acredita felipe que eu fiz isso ano passado por diversão vc acreditaKKKKKKKKKKKKKKKKKKKKKKKKKk acredita