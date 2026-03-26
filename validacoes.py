def validar_nome(nome):
    nome = nome.strip()
    if not nome:
        raise ValueError("O nome deve conter letras")
    return nome

def validar_senha(senha):
    senha = senha.strip()
    if len(senha) <= 5:
        raise ValueError("A senha deve conter no minimo 5 caracteres!")
    return senha
    
def validar_idade(idade):
    idade = idade.strip()
    idade = int(idade)
    if idade > 120 or idade < 0:
        raise ValueError("Insira uma idade valída!!")
    return idade

def validar_sexo(sexo):
    sexo = sexo.strip().lower()[0]
    if sexo != "m" and sexo != "f":
        raise ValueError("Insira uma sexualidade valida!")
    return sexo

def validar_peso(peso):
    peso = float(peso.strip())
    if peso > 200 or peso < 40:
        raise ValueError("Peso invalido, digite novamente um peso valido!")
    return peso

def validar_altura(altura):
    altura = float(altura.strip())
    if altura < 1.00 or altura > 3.00:
        raise ValueError("Altura invalida, insira uma altura valida!")
    return altura

def validar_objetivo(obj):
    obj_validos = ["p", "g", "m"]
    obj = obj.strip().lower()
    if obj not in obj_validos:
        raise ValueError("Digite um objetivo validco conforme informado.")
    return obj

def fator_atividade(fator):
    fator = fator.strip()
    fator = int(fator)
    if fator < 0 or fator > 5:
        raise ValueError("Digite um fator de atividade valido!")
    return fator

#-------------------------- VALIDAR ALIMENTO ------------------------------------------

def validar_nome_alimento(nome):
    nome = nome.strip()
    if len(nome) <= 0:
        raise ValueError("Digite o nome do alimento")
    return nome

def validar_quantidade_alimento(quantidade):
    quantidade = float(quantidade)
    if quantidade <= 0:
        raise ValueError("Digite uma quantidade valida! ")
    return quantidade

