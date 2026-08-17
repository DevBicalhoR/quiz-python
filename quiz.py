from time import sleep
print("\033[1;34mSeja muito bem vindo ao quiz do Bicalho!\033[m")
answer_user = input("\033[1;34mQuer começar? (S/N)\033[1;33m ").upper().strip()

if answer_user != "S":
    print("\033[1;31mFinalizando...\033[1;31m")
    sleep(1)
    quit()

score = 0

print("Começando...")
sleep(1)
print("\033[1;34mNa mitologia nórdica, como é chamado o longo inverno de três anos que antecede o Ragnarök?? \n (A) Ginnungagap \n (B) Fimbulwinter \n (C) Yggdrasil \n (D) Bifröst \n ")
answer_1 = input("Resposta:\033[1;33m ").upper().strip()

if answer_1 == "B":
    print("\033[1;32mCorrect!\033[m \n")
    score += 1
    sleep(1)
else:
    print("\033[1;31mIncorrect!\033[m \n")
    sleep(1)

print("\033[1;34mQual é o nome da árvore que conecta os nove mundos? \n (A) Yggdrasil \n (B) Bifröst \n (C) Midgard \n (D) Valhalla \n ")
answer_2 = input("Resposta:\033[1;33m ").upper().strip()

if answer_2 == "A":
    print("\033[1;32mCorrect!\033[m \n")
    score += 1
    sleep(1)
else:
    print("\033[1;31mIncorrect!\033[m \n")
    sleep(1)

print("\033[1;34mQual é o reino dos deuses Æsir? \n (A) Vanaheim \n (B) Asgard \n (C) Alfheim \n (D) Midgard \n ")
answer_3 = input("Resposta:\033[1;33m ").upper().strip()
if answer_3 == "B":
    print("\033[1;32mCorrect!\033[m \n")
    score += 1
    sleep(1)
else:
    print("\033[1;31mIncorrect!\033[m \n")
    sleep(1)

if score > 0:
    print("\033[1;34mParabéns, você acertou \033[1;32m{}\033[1;34m questões!\033[m".format(score))
else:
    print("\033[1;31mNão foi desta vez :/ , boa sorte na próxima!\033[m")