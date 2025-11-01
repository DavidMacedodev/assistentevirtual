from time import sleep

def iniciar_compressor():
    ...

    return True

def atuar_sobre_compressor(acao, dispositivo):
    if acao in ["ligar", "desligar"] and dispositivo == "compressor":
        print(f"compressor executando a ação: {acao}")

        ...
    else:
        print("compressor não executará esta ação")


