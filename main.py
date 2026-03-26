from Registro_diario import RegistroDiario
from funcoes import fazer_cadastro, checar_existencia_usuarios, criar_usuarios, login_usuario, cadastrar_alimentos
from time import sleep

while True:
    decisao1 = input("[1]Criar conta\n[2]Acessar conta\n[0]Sair\nO que gostaria de fazer?: ")
    if decisao1 == "1":
        fazer_cadastro()
    elif decisao1 == "2":
        if checar_existencia_usuarios():
            usuarios = criar_usuarios()
            usuario_online = login_usuario(lista_usuarios=usuarios)
            if usuario_online:
                print(f"Bem vindo {usuario_online.nome}\n\n")
                lista_alimentos = cadastrar_alimentos(usuario_online)
                print("Gerando seu resumo diario...")
                sleep(3)
                registro = RegistroDiario(usuario_online, lista_alimentos)
                registro.resumo_total()

            else:
                print("Nome ou senha incorretos.")
        else:
            print("Ainda nao possuem usuarios cadastrados.")
    elif decisao1 == "0":
        print("Saindo...")
        sleep(2)
        print("Obrigado!")
        break

            