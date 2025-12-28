 jogos = [
    'The Legend of Zelda: Breath of the Wild - R$ 250',
    'God of War - R$ 200',
    'Red Dead Redemption 2 - R$ 180',
    'Minecraft - R$ 100',
    'The Witcher 3: Wild Hunt - R$ 150',
    'Cyberpunk 2077 - R$ 220',
    'Halo Infinite - R$ 180',
]
extrato = []

while True:
    print("\nSistema de compras")
    print("Escolha um jogo para comprar:")
    for idx, jogo in enumerate(jogos):
        print(f"{idx + 1} - {jogo}")

    
    escolha = int(input("Digite o número do jogo desejado: "))

    
    if 1 <= escolha <= len(jogos):
        jogo_escolhido = jogos[escolha - 1]
        print(f"\nVocê escolheu: {jogo_escolhido}")

        
        confirmar = input("Deseja confirmar a compra? (s/n): ")
        if confirmar.lower() == 's':
            
            while True:
                senha_digitada = input("Digite a senha do cartão (6 dígitos): ")

            
                if senha_digitada.isdigit() and len(senha_digitada) == 6:
                    print("Senha autorizada! Compra confirmada.")
                    extrato.append(f"Jogo: {jogo_escolhido} - Valor: {jogo_escolhido.split(' - ')[1]}")
                    break
                else:
                    print("Senha inválida. Por favor, digite uma senha de 6 dígitos numéricos.")

            
            print("\nComprovante de Compra:")
            print(f"Jogo: {jogo_escolhido}")
            print(f"Valor: {jogo_escolhido.split(' - ')[1]}")
        else:
            print("Compra cancelada.")
        
        
        continuar = input("\nDeseja realizar outra compra? (s/n): ")
        if continuar.lower() != 's':
            print("🟢 Atendimento finalizado! Obrigado pela sua compra!")
            break
    else:
        print("Escolha inválida. Por favor, tente novamente.")