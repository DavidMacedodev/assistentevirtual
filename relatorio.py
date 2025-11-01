from time import sleep

def iniciar_relatorio():
    ...

    return True

def atuar_sobre_relatorio(acao, dispositivo):
    if acao == "gerar" and dispositivo in ["relatorio", "relatório"]:
        print(f"relatório executando a ação: {acao}")

        ...
    else:
        print("relatório não executará esta ação")


