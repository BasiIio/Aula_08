def verificar_excesso(peso):
    return peso > 100

def calcular_multa(peso):
    if verificar_excesso(peso):
        excesso = peso - 100
        return excesso * 4

def mostrar_resultado():
    peso = float(input("Digite o peso total de peixes: "))
    
    if verificar_excesso(peso):
        multa = calcular_multa(peso)
        print("Houve excesso de peso.")
        print("Valor da multa: R$", multa)
    else:
        print("Não houve excesso de peso.")
        print("Sem multa.")

mostrar_resultado()