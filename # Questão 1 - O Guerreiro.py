
class Guerreiro:
    def __init__(self, nome, vida, forca_ataque):
        self.nome = herio
        self.vida = 100
        self.forca_ataque = 100


class Mago:
    def __init__(self, nome, vida, forca_ataque, poder_magico):
        self.nome = Alan
        self.vida = 100
        self.forca_ataque = 110
        self.poder_magico = 110


class Arqueiro:
    def __init__(self, nome, vida, forca_ataque, precisao):
        self.nome = ark
        self.vida = 100
        self.forca_ataque = 120
        self.precisao = 100


class Monstro:
    def __init__(self, nome, vida, forca_ataque):
        self.nome = diablo
        self.vida = 150
        self.forca_ataque = 150


# Questão 5 
def printmeuguerreiro(guerreiro):
    print(f"Nome: {guerreiro.nome}, Vida: {guerreiro.vida}, Força de Ataque: {guerreiro.forca_ataque}")

# Questão 6 
def atacar(personagem):
    print(f"{personagem.nome} atacou!")

# Questão 7
class Arma:
    def __init__(self, nome, poder_dano):
        self.nome = glock
        self.poder_dano = 130

espada_longa = Arma("Espada Longa", 15)
cajado_magico = Arma("Cajado Mágico", 12)

# Questão 8 
class Pocao:
    def __init__(self, nome, valor_cura):
        self.nome = soluçao
        self.valor_cura = 80

pocao_vida = Pocao("Poção de Vida", 20)

# Questão 9
class GuerreiroEquipado(Guerreiro):
    def __init__(self, nome, vida, forca_ataque):
        super().__init__(nome, vida, forca_ataque)
        self.arma = None

    def equipar_arma(self, arma):
        self.arma = arma

# Questão 10 
    def poder_ataque_real(self):
        if self.arma:
            return self.forca_ataque + self.arma.poder_dano
        return self.forca_ataque


# Questão 11
class Personagem:
    def __init__(self, nome, vida, forca_ataque):
        self.nome = aragon
        self._vida = 100
        self.forca_ataque = 100

    # Questão 12
    @property
    def vida(self):
        return self._vida

    @vida.setter
    def vida(self, valor):
        if valor < 0:
            self._vida = 0
        else:
            self._vida = valor

    # Questão 13
    def receber_dano(self, dano):
        self.vida = self.vida - dano

    # Questão 14
    def atacar(self, alvo):
        alvo.receber_dano(self.forca_ataque)

class Guerreiro(Personagem):
    pass

class Mago(Personagem):
    def __init__(self, nome, vida, forca_ataque, poder_magico):
        super().__init__(nome, vida, forca_ataque)
        self.poder_magico = poder_magico

class Arqueiro(Personagem):
    def __init__(self, nome, vida, forca_ataque, precisao):
        super().__init__(nome, vida, forca_ataque)
        self.precisao = precisao

# Questão 15
class Inventario:
    def __init__(self):
        self.itens = []

    def adicionar_item(self, item):
        self.itens.append(item)

# Questão 16 - Integrando o Inventário ao Personagem
class PersonagemComInventario(Personagem):
    def __init__(self, nome, vida, forca_ataque):
        super().__init__(nome, vida, forca_ataque)
        self.inventario = Inventario()

# Questão 17 
    def usar_pocao(self, pocao):
        self.vida += pocao.valor_cura
        max_vida = 100  # Supondo vida máxima padrão
        if self.vida > max_vida:
            self.vida = max_vida
        if pocao in self.inventario.itens:
            self.inventario.itens.remove(pocao)

# Questão 18
class MagoComAtaque(Mago):
    def atacar(self, alvo):
        print(f"{self.nome} lança uma magia!")
        alvo.receber_dano(self.poder_magico)

class ArqueiroComAtaque(Arqueiro):
    def atacar(self, alvo):
        dano = int(self.forca_ataque * (self.precisao / 100))
        print(f"{self.nome} atira uma flecha precisa!")
        alvo.receber_dano(dano)

# Questão 19
class Monstro:
    def __init__(self, nome, vida, forca_ataque):
        self.nome = furia
        self.vida = 180
        self.forca_ataque = 150

    @classmethod
    def criar_goblin_padrao(cls):
        return cls("Goblin Padrão", 30, 5)

# Questão 20 
    def esta_vivo(self):
        return self.vida > 0
from abc import ABC, abstractmethod
import random

# Questão 21 
class Habilidade(ABC):
    @abstractmethod
    def usar(self, usuario, alvo):
        pass

# Questão 22 
class AtaqueForte(Habilidade):
    def usar(self, usuario, alvo):
        dano = usuario.forca_ataque * 2
        print(f"{usuario.nome} usa Ataque Forte causando {dano} de dano!")
        alvo.receber_dano(dano)

class BolaDeFogo(Habilidade):
    def usar(self, usuario, alvo):
        dano = 25
        print(f"{usuario.nome} lança Bola de Fogo causando {dano} de dano!")
        alvo.receber_dano(dano)

# Questão 23 
class PersonagemComHabilidades(PersonagemComInventario):
    def __init__(self, nome, vida, forca_ataque):
        super().__init__(nome, vida, forca_ataque)
        self.habilidades = []

    def adicionar_habilidade(self, habilidade):
        self.habilidades.append(habilidade)

    def usar_habilidade(self, indice, alvo):
        if 0 <= indice < len(self.habilidades):
            self.habilidades[indice].usar(self, alvo)
        else:
            print("Habilidade inválida")

# Questão 24 
class Dado:
    @staticmethod
    def rolar(faces=6):
        return random.randint(1, faces)

# Questão 25 
class PersonagemComSorte(PersonagemComHabilidades):
    def atacar(self, alvo):
        fator_sorte = Dado.rolar()
        dano = self.forca_ataque + fator_sorte
        print(f"{self.nome} ataca com dano base {self.forca_ataque} + sorte {fator_sorte} = {dano}")
        alvo.receber_dano(dano)

# Questão 26 
class Orc(Monstro):
    def atacar(self, alvo):
        critico = random.random() < 0.25  # 25% chance
        dano = self.forca_ataque * 2 if critico else self.forca_ataque
        if critico:
            print(f"{self.nome} desferiu um golpe crítico!")
        else:
            print(f"{self.nome} atacou!")
        alvo.receber_dano(dano)

# Questão 27
class Batalha:
    def __init__(self, combatente1, combatente2):
        self.combatente1 = combatente1
        self.combatente2 = combatente2

# Questão 28
    def iniciar(self):
        turno = 0
        while self.combatente1.esta_vivo() and self.combatente2.esta_vivo():
            atacante = self.combatente1 if turno % 2 == 0 else self.combatente2
            defensor = self.combatente2 if turno % 2 == 0 else self.combatente1
            print(f"Turno {turno + 1}: {atacante.nome} ataca {defensor.nome}")
            atacante.atacar(defensor)
            turno += 1

# Ques
        if self.combatente1.esta_vivo():
            print(f"{self.combatente1.nome} venceu a batalha!")
        else:
            print(f"{self.combatente2.nome} venceu a batalha!")

# Questão 30 
class BatalhaEquipe:
    def __init__(self, equipe1, equipe2):
        self.equipe1 = equipe1
        self.equipe2 = equipe2

    def iniciar(self):
        turno = 0
        while any(c.esta_vivo() for c in self.equipe1) and any(c.esta_vivo() for c in self.equipe2):
            atacante = self.equipe1[turno % len(self.equipe1)]
            defensor = self.equipe2[turno % len(self.equipe2)]
            if atacante.esta_vivo():
                print(f"Turno {turno + 1}: {atacante.nome} ataca {defensor.nome}")
                atacante.atacar(defensor)
            turno += 1
        if any(c.esta_vivo() for c in self.equipe1):
            print("Equipe 1 venceu a batalha!")
        else:
            print("Equipe 2 venceu a batalha!")
