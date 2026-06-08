inter_vitorias = 0
gremio_vitorias = 0
empates = 0
grenais = 0

while True:
    inter, gremio = map(int, input().split())

    grenais += 1

    if inter > gremio:
        inter_vitorias += 1
    elif gremio > inter:
        gremio_vitorias += 1
    else:
        empates += 1

    print(f"Novo grenal (1-sim 2-nao)")

    while True:
        opcao = int(input())

        if opcao == 1:
            break
        
        elif opcao == 2:
            
            print(f"{grenais} grenais")
            print(f"Inter:{inter_vitorias}")
            print(f"Gremio:{gremio_vitorias}")
            print(f"Empates:{empates}")

            if inter_vitorias > gremio_vitorias:
                print("Inter venceu mais")
            else:
                print("Nao houve vencedor")
            exit()
