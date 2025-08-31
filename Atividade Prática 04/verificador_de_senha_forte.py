while True:
    senha = input("Digite uma senha forte (pelo menos 8 caracteres e pelo menos um número) ou 'sair' para encerrar: ")

    if senha.lower() == 'sair':
        print("Programa encerrado.")
        break

    if len(senha) < 8:
        print("A senha deve ter pelo menos 8 caracteres.")
        continue

    tem_numero = any(c.isdigit() for c in senha)
    if not tem_numero:
        print("A senha deve conter pelo menos um número.")
        continue

    print("Senha forte válida!")
    break