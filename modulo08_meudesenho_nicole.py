'''

3 desenhos favoritos 
Snoopy - Lucy
Toy Story - Jessie
Hora de Aventura - Princesa Jujuba
My Little Pony - Rainbow Dash
''' 


class BonecoToyStory:
    def __init__(self, nome, dono, frase_de_efeito):
        self.nome = nome
        self.dono = dono
        self.frase_de_efeito = frase_de_efeito

jessie = BonecoToyStory(
    nome = "Jessie",
    dono = "Andy",
    frase_de_efeito = "Yeehaw!"
)

buzzLightyear = BonecoToyStory(
    nome = "Buzz Lightyear",
    dono = "Andy",
    frase_de_efeito = "Ao infinito e além!"
)

senhor_batata = BonecoToyStory(
    nome = "Senhor Batata",
    dono = "Andy",
    frase_de_efeito = "Ei, Hamm, olha só. Eu sou Picasso!"
)

woody = BonecoToyStory(
    nome = "Woody",
    dono = "Andy",
    frase_de_efeito = "Tem uma cobra na minha bota!"
)



print(f'Nome: {woody.nome} | Dono: {woody.dono} | frase: {woody.frase_de_efeito}')