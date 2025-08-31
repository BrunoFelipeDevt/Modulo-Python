def eh_palindromo(texto):
    texto_limpo = ''.join(char.lower() for char in texto if char.isalnum())

    return texto_limpo == texto_limpo[::-1]

print("Verificador de Palíndromo")
texto = input("Digite uma palavra ou frase: ")

if eh_palindromo(texto):
    print("Sim")
else:
    print("Não")