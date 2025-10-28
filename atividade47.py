# Contagem Regressiva para Inicialização do Sistema
# Use for para exibir uma contagem regressiva de 10 até 0 e, ao final, mostre “Sistema inicializado com sucesso!”

contador = 11

while contador > -1:
    contador -= 1
    if contador == -1:
        print("SISTEMA INICIADO COM SUCESSO!")
        break
    else:
        print(contador)