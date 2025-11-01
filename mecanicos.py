from time import sleep

def iniciar_mecanicos():
    ...

    return True

def atuar_sobre_mecanicos(acao, dispositivo):
    if acao == "listar" and dispositivo in ["mecanicos", "mecânicos"]:
        print(f"mecânicos executando a ação: {acao}")

        ...
    else:
        print("mecânicos não executarão esta ação")


