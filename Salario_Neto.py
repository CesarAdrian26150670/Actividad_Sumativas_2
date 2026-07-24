#Progrma para calcular el selario neto

Salario_Bruto=float(input("Ingresa tu Salario Bruto:"))
Porcentaje=float(input("Ingresa el % porcentaje:"))
deducciones=float(input("ingresa la Deduccion:"))

Impuesto=Salario_Bruto*(Porcentaje/100)
Salario_Neto=Salario_Bruto-Impuesto-deducciones

print("Salario neto es: ",Salario_Neto)