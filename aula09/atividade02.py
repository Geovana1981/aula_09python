def IMC (p, a):
    imc = p / (a * a)
    return imc


peso = float(input(f"Informe o peso da pessoa: "))
altura = float(input(f"Informe a altura da pessoaD: "))

imc_calculado = IMC(peso , altura)

if imc_calculado < 17:
    print("Muito abaixo do peso")
elif imc_calculado <= 18.4:
    print("Abaixo do peso")
elif imc_calculado <= 24.9:
    print("Peso Normal")
elif imc_calculado <= 29.9:
    print("Acima do peso")
elif imc_calculado <= 34.9:
    print("Obesidade grau I")
elif imc_calculado <= 40:
    print("Obesidade grau II")
else:
    print("Obesidade grau III")




