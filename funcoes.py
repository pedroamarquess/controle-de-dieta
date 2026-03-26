import json
import os
from Usuario import Usuario, UsuarioGanhoMassa, UsuarioManutencao, UsuarioPerdaPeso
from Alimentos import Alimentos
import validacoes

def fazer_cadastro():

    campos = [
        ("nome", "Insira seu nome: ", validacoes.validar_nome),
        ("senha_acesso", "Digite sua senha de acesso: ", validacoes.validar_senha),
        ("idade", "Digite sua idade: ", validacoes.validar_idade),
        ("sexo", "Digite sua sexualidade (F ou M): ", validacoes.validar_sexo),
        ("peso", "Digite seu peso em Kg: ", validacoes.validar_peso),
        ("altura", "Digite sua altura em metros: ", validacoes.validar_altura),
        ("objetivo", "Digite seu objetivo (perda de peso, ganho de massa, manutenção) (digite a inicial de seu obj): ", validacoes.validar_objetivo),
        ("fator_de_atividade", "Das notas 1, 2, 3, 4 e 5, qual a frequencia de atividade fisica: ", validacoes.fator_atividade)
    ]
    #dados_dict = {chave : conv(input(msg)) for chave, msg, conv in campos}
    dados_dict = {}
    for chave, msg, validar in campos:
        while True:
            try:
                dados_dict[chave] = validar(input(msg))
                break
            except ValueError as e:
                print(f"Resposta invalida, {e}")
    
    if os.path.exists("usuarios.json"):
        with open("usuarios.json", "r", encoding="utf-8") as f:
            usuarios = json.load(f)
    else:
        usuarios = []

    usuarios.append(dados_dict)
    with open('usuarios.json', 'w', encoding='utf-8') as f:
        json.dump(usuarios ,f, ensure_ascii=False, indent=4)



    
def checar_existencia_usuarios():
    if os.path.exists("usuarios.json"):
        return True
    else:
        return False

def criar_usuarios():
    lista_usuarios = []
    with open("usuarios.json", "r", encoding="utf-8") as f:
        usuarios = json.load(f)
    for usuario in usuarios:
        usuario_adicionado = Usuario(**usuario)
        if usuario_adicionado.objetivo == "p":
            usuario_adicionado = UsuarioPerdaPeso(**usuario)
        elif usuario_adicionado.objetivo == "g":
            usuario_adicionado = UsuarioGanhoMassa(**usuario)
        elif usuario_adicionado.objetivo == "m":
            usuario_adicionado = UsuarioManutencao(**usuario)
        lista_usuarios.append(usuario_adicionado)
    return lista_usuarios

def login_usuario(lista_usuarios):
    nome = input("Digite seu nome de usuario: ")
    senha = input("Digite sua senha para login: ")
    for usuario in lista_usuarios:
        if nome == usuario.nome and senha == usuario.get_senha:
            return usuario
    return False       

def cadastrar_alimentos(usuario_online):
    lista_alimentos = []
    while True:
        campos = [
            ("nome","Insira o nome do alimento que voce comeu: ", validacoes.validar_nome_alimento),
            ("quantidade","Insira quantas gramas desse alimento voce ingeriu: ", validacoes.validar_quantidade_alimento),
            ("cal_porcao", "Insira a quantidade de caloria por 100 g desse alimento: ", validacoes.validar_quantidade_alimento),
            ("proteina","Insira a quantidade de proteina por 100 g desse alimento: ", validacoes.validar_quantidade_alimento),
            ("carboidrato","Insira a quantidade de carboidrato por 100 g desse alimento: ", validacoes.validar_quantidade_alimento),
            ("gordura","Insira a quantidade de gordura por 100 g desse alimento: ", validacoes.validar_quantidade_alimento),
        ]

        dados_alimento = {"usuario": usuario_online}
        for chave, msg, validar in campos:
            while True:
                try:
                    dados_alimento[chave] = validar(input(msg))
                    break
                except ValueError as erro:
                    print(f"Erro de entrada: {erro}, Insira um valor valido!")
        alimento = Alimentos(**dados_alimento)
        lista_alimentos.append(alimento)
        decisao2 = input("Gostaria de cadastrar outro alimento (digite 's' para sim e 'n' para nao)? ").lower()
        if decisao2 == "n":
            return lista_alimentos

