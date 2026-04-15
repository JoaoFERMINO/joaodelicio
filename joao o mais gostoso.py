
print("=== CÁLCULO DE VIAGEM ===")


distancia = float(input("Digite a distância da viagem em km: "))


if distancia < 0:
    print("Erro: A distância não pode ser negativa!")
else:

    if distancia <= 200:
        valor_por_km = 0.50
        valor_total = distancia * valor_por_km
    else:
        valor_por_km = 0.45
        valor_total = distancia * valor_por_km
    
    print(f"\nDistância: {distancia} km")
    print(f"Valor por km: R$ {valor_por_km:.2f}")
    print(f"Valor total da viagem: R$ {valor_total:.2f}")