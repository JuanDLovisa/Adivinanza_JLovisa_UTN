import string
import random
import time

intentos = 15

letras = list(string.ascii_letters)

letraElegida = random.choice(letras)

while(True):
    time.sleep(0.5)
    print("Se ha elegido una letra random, trate de adivinarla")
    
    while(intentos>0):
        seleccion = input("Ingrese una letra --> ")
        
        if(letraElegida == seleccion):
            time.sleep(0.3)
            puntaje = (intentos/15)*100
            print(f"\nUsted ha adivinado la letra, su puntaje es: {puntaje:.2f}")
            
            time.sleep(0.3)
            match puntaje:
                case p if p>80:
                    print("Adivinador nato\n")
                case p if p<80 and p>60:
                    print("Adivinador experto\n")
                case p if p>40:
                    print("Adivinador novato\n")
                case p if p>1:
                    print("Adivinador amateur\n")
                case p if p==0:
                    print("No adivinador\n")
            
            time.sleep(0.3)
            input("Presione enter...")
            exit()
        else:
            time.sleep(0.3)
            print(f"\nLetra incorrecta, tiene {intentos-1} intentos.")
            if (intentos-1 == 0):
                print(f"Letra incorrecta, se ha quedado sin intentos.")
                exit()
            
        intentos = intentos - 1
