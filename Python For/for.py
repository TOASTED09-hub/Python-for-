qtd_vendedores = int(input("Quantos vendedores fazem parte da equipe? "))
qtd_dias = int(input("Quantos dias serão analisados? "))

total_equipe = 0
maior_venda_dia = 0

nome_maior_vendedor = ""
maior_total_vendedor = 0

for vendedor in range(qtd_vendedores):

    nome = input("Digite o nome do vendedor: ")

    total_vendido = 0
    dias_folga = 0

    for dia in range(qtd_dias):

        venda = float(input(f"Valor vendido no dia {dia + 1}: R$ "))

        if venda == 0:
            dias_folga += 1

        elif venda < 0:
            print("Valor negativo ignorado.")

        else:
            total_vendido += venda

            if venda > maior_venda_dia:
                maior_venda_dia = venda

    media = total_vendido / qtd_dias

    print("\n--- RELATÓRIO DO VENDEDOR ---")
    print("Nome:", nome)
    print(f"Total vendido: R$ {total_vendido:.2f}")
    print(f"Média diária: R$ {media:.2f}")
    print("Dias de folga:", dias_folga)

    total_equipe += total_vendido

    if total_vendido > maior_total_vendedor:
        maior_total_vendedor = total_vendido
        nome_maior_vendedor = nome

print("RELATÓRIO FINAL")
print(f"Total vendido pela equipe: R$ {total_equipe:.2f}")
print("Vendedor que mais vendeu:", nome_maior_vendedor)
print(f"Maior venda em um único dia: R$ {maior_venda_dia:.2f}")