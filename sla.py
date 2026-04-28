class Pessoa():

    def __init__(self, nome='', idade='', sexo=''):
        self.nome = nome
        self.idade = idade
        self.sexo = sexo

    def informar(self):
        return f"Olá, Eu sou {self.nome}, tenho {self.idade}, e sou {self.sexo}"


# instanciando
fernando = Pessoa(nome = 'fernando', idade = 67, sexo = 'six-seven')

print(fernando.informar())