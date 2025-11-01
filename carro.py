from time import sleep

def iniciar_carro():
    ...

    return True

def atuar_sobre_carro(acao, dispositivo):
    if acao in ["elevar", "abaixar"] and dispositivo == "carro":
        print(f"carro executando a ação: {acao}")

        ...
    else:
        print("carro não executará esta ação")


