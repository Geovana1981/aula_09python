kg = float(input("Inofrme o peso:"))

if kg > 100:
    multa = 4 * (kg - 100)
    print (f"Pelo de excsso de peso, sua multa será de: R$ {multa}")

else:
    print("Sem excesso de peso.")