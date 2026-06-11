from getpass import getpass
import os

# Jogo da Forca
# Solicita ao usuário que digite a palavra a ser adivinhada, usando getpass para ocultar a entrada
palavra = getpass("digite a palavra que você quer que o outro jogador adivinhe: ")
# Verifica se a palavra contém apenas letras, caso contrário, solicita novamente
while not palavra.isalpha(): 
    print('Por favor, digite uma palavra válida (apenas letras).')
    palavra = getpass("digite a palavra que você quer que o outro jogador adivinhe: ")
    
# Limpa a tela para que o outro jogador não veja a palavra digitada
os.system('cls' if os.name == 'nt' else 'clear') 
# Converte a palavra para minúscula para facilitar a comparação
palavra = palavra.lower() 
# Lista para armazenar as letras digitadas pelo usuário
letra_palavra = [] 

letra = input('Digite uma letra: ')
 # Converte a letra para minúscula para facilitar a comparação
letra = letra.lower()
# Contador de erros, o jogador perde após 6 erros
erros = 0 


# Loop principal do jogo, continua enquanto o jogador estiver digitando letras
while letra:
        # Verifica se o usuário digitou apenas uma letra
        while len(letra) != 1 or not letra.isalpha():
            print('Por favor, digite apenas uma letra.')
            letra = input('Digite uma letra: ').lower()
        # Verifica se a letra já foi digitada antes
        if letra in letra_palavra:
            print('Você já digitou essa letra antes.')
        else:
            letra_palavra.append(letra)
        # Verifica se a letra está na palavra
            if letra not in palavra: 
                print('Letra não encontrada na palavra.')
                erros += 1
        # Adiciona a letra à lista de letras digitadas
        if letra not in letra_palavra:
            letra_palavra.append(letra)
        # Cria a palavra escondida com base nas letras digitadas
        palavra_escondida = ''
        # Itera sobre cada letra da palavra e verifica se ela foi digitada
        for letras_palavra in palavra:
            if letras_palavra in letra_palavra:
                palavra_escondida += letras_palavra
            else:
                palavra_escondida += '*'
        # Verifica se o jogador perdeu ou ganhou
        if erros >= 6:
            print('Você perdeu! A palavra era: ' + palavra)
            print('Letras digitadas: ' + ', '.join(letra_palavra))
            break
        # Exibe o progresso atual e os erros
        print('progresso atual: ' + palavra_escondida)
        print(f'Erros: {erros}/6')
        print('Letras digitadas: ' + ', '.join(letra_palavra))
        print('-' * 30)
        # Verifica se o jogador ganhou
        if '*' not in palavra_escondida:
            print('Parabéns, você encontrou a palavra!')
            break
        letra = input('Digite uma letra: ').lower()