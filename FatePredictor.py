# Escribe tu código aquí :-)
# Escribe tu código aquí :-)
import time
import random
import winsound
import emoji
import os
#musica de fondo
winsound.PlaySound("bgm.wav",winsound.SND_LOOP + winsound.SND_ASYNC)
#placeholder welcome text
#dato para calculo de futuro

#recordar poner emojis

print(emoji.emojize(":sparkles: Bienvenido al Oracle:sparkles:"))
pregunta= str(input("Quisiera iniciar el programa..? Y o N: "))
count= 0
while pregunta == "Y" or pregunta == "y":
    calc2 = 0
    calc3= 0
    time.sleep(2)
    #el programa se acuerda si habias repetido
    count= count+1
    if count > 1:
        print("Entonces el futuro se cambiara.")
        time.sleep(2)
        print("Ahem...Empezemos de nuevo.")
        time.sleep(2)
    print("...Todos saben que debes vivir en el presente, pero a cualquier la da una curiosidad el futuro, ¿no?")
    time.sleep(3)
    print("pues eso estamos aqui para satisfacer...")
    time.sleep(3)
    print("Y solo tomara unas simples preguntas, que simple, no?")
    time.sleep(3)
    nom2= "..."
    if count > 1:
        nom2= str(input("empezemos con tu nombre, quien eres?: "))
    else:
        nom= str(input("empezemos con tu nombre, quien eres?: "))

    #programa usa cuantos caracteres tiene tu nombre para tu futuro
    if count > 1:
        calc = len(nom2)
    else:
        calc = len(nom)

    print("...")
    time.sleep(2)
    #busque en internet y asi salio como poner los "" en un str
    if count > 1:
        print("\"",nom2,"\"")
    else:
        print("\"",nom,"\"")
    time.sleep(2)
    if nom2 == nom:
        print("Otro maravilloso nombre")
    else:
        print("Un maravilloso nombre.")
    time.sleep(2)
    edad= int(input("y que de los años que has pasado en la tierra?: "))
    if edad <= (10):
        winsound.PlaySound("weird.wav",winsound.SND_FILENAME)
        print("disculpe, es demasiado...")
        time.sleep(2)
        print("joven para esta prueba,")
        time.sleep(2)
        print( "por favor viva su vida")
        time.sleep(2)
        print("y regrese cuando este listo.")
        time.sleep(4)
        os._exit(0)
    elif edad >= (100):
        winsound.PlaySound("weird.wav",winsound.SND_FILENAME)
        print("disculpe, su futuro ya ha pasado")
        time.sleep(2)
        print("y el mas alla esta por la esquina.")
        time.sleep(2)
        print("disfrute el poco tiempo que tiene, si?")
        time.sleep(4)
        os._exit(0)
    if edad >= 50 and edad < 100:
        print("Hm...un poco tarde para estar haciendo una prueba como esta...¿no crees?")
        time.sleep(2)
        print("En todo caso...")
    elif edad <= 40 and edad > 1:
        print("Hm...un poco temprano para estar haciendo una prueba como esta...¿no crees?")
        time.sleep(2)
        print("En todo caso...")
    mes= int(input("Cual ha sido el mes de su nacimiento? Coloque el numero correspondiente: "))
    patience=0
    #el programa tiene paciencia, y el usuario la puede probar.
    #si la paciencia se acaba, el programa tambien se acaba
    while mes > 12 or mes < 1:

        patience= patience+1
        if patience == 1:
            time.sleep(3)
            print("Interesante")
            time.sleep(2)
            print("No se habia considerado ese calendario...")
            time.sleep(2)
            print("porfavor use el calendario gregoriano, ¿si?")
            mes = int(input("intentelo de nuevo por favor: "))
        elif patience == 2:
            winsound.PlaySound("weird.wav",winsound.SND_FILENAME)
            mes=int(input("porfavor no pruebe mi paciencia...: "))
        elif patience > 3:
            winsound.PlaySound("weird.wav",winsound.SND_FILENAME)
            print("Hmm...Supongo que no es para todos.")
            time.sleep(5)
            os._exit(0)
    if patience == 2:
        time.sleep(2)
        print("ahem...gracias.")
        winsound.PlaySound("bgm.wav",winsound.SND_LOOP + winsound.SND_ASYNC)
        time.sleep(2)
    #aqui el programa considera tu mes de nacimiento
    #y hace adjustes si reconoce algun evento en ese tiempo
    if mes == 12:
        print("haha...que navideño..")
        calc3 = calc3 + 20
    elif mes == 10:
        calc3 = calc3 + 30
        print("¿El mes de brujeria...?")
        print("...interesante.")
    elif mes == calc3 + 10:
        print("el mes del amor...")
        print("haha...una cosa tan absurda..")
    patience2=0
    time.sleep(3)
    preg = str(input("Digame...usted cree que ha vivido una vida buena, y mas que nada, honesta..?; "))
    if preg == "no" or preg == "No":
        calc3 = calc3 + 10
        time.sleep(2)
        print("interesante")
        time.sleep(2)
        print("Dice que no ha vivido una vida honesta...")
        time.sleep(2)
        print("pero decide usar honestidad cuando respondiendo la pregunta...")
        time.sleep(2)
        print("muy interesante.")
    elif preg == "si" or preg == "Si":
        calc2 = calc2 + 5
        print("interesante")
        time.sleep(2)
        preg_2= str(input("Usted cree que es humilde..?: "))
        if preg_2 == "no" or preg_2 == "No":
            #el programa considera que en realidad, podrias ser humilde
            calc2 = calc2 - 5
            time.sleep(2)
            print("hmm..")
            time.sleep(3)
            print("Entiendo.")
            time.sleep(3)
        elif preg_2 == "si" or preg_2 == "Si":
            #el programa considera que no eres tan humilde
            calc2= (calc2 + 5)
            print("¿Es asi..?")
            time.sleep(2)
            print("Hm...Pues aqui no se juzga sobre eso, solo su futuro.")
    else:
        patience2 = patience2+1
        print("¿...hm?")
        time.sleep(5)
        print("disculpame...no te he escuchado bien.")
        preg = str(input("repitamelo porfavor."))
    while patience2 > 0:

        #si le pruebas la paciencia al programa, se enfada contigo y altera tu futuro...
        calc2 = calc2 +2
        #se acuerda si ya le probaste la paciencia
        if patience > 0:
            calc2 = calc2 +20
            print("¿porque insistes en resistir...?")
        print("...")
        time.sleep(5)
        preg = str(input("No es una pregunta opcional...: "))

    preg2 = str(input("Digame, porque ha decidio empezar esta prueba...?: "))
    if preg2 == "porque si" or preg2 == "Porque si":
        print("...muy original")
        calc2 = calc2 + 5
    pregCheck = len(preg2)

    #programa considera tu razonamiento para la prueba y te suma o quita puntos del futuro
    if pregCheck <= (12):
        print("Hm...")
        time.sleep(3)
        print("un poco breve, ¿no crees?")
        calc2= (calc2 + 5)
    elif pregCheck > 12 and pregCheck < 30:
        print("...Hm")
        time.sleep(2)
        print("Creo entender.")
        calc4 = (0)
    elif pregCheck >= 30:
        print("...Hm...")
        time.sleep(4)
        print("Honestamente, no pense que tendrias tanto que decir...")
        calc4 = (5)

    time.sleep(4)
    print("Gracias.")
    if patience == 0 and patience2 == 0:
        print("Por tus maravillosas respuestas.")
        calc3 = calc3 + 5
    elif patience > 0 or patience2 > 0:
        print("Por tus...ahem...respuestas.")
        calc2 = calc2 +5
    time.sleep(3)
    print("Solo queda determinar tu futuro.")
    time.sleep(2)
    print("un segundo porfavor...")
    time.sleep(6)
    #se sumas todos los valores del futuro
    #calc: el neutral
    #calc2: la maldad
    #calc3: lo bueno
    calcFinal = (calc+calc2+calc3)
    #la variable es para añardirle un factor que uno no puede predecir
    variable= random.randint(1,10)
    print(calcFinal)
    if calcFinal < 12:
        print("Disculpeme...su futuro...no se ve bien.")
        time.sleep(2)
        print("Como todos, enfrenteras muchas maldades del mundo")
        time.sleep(1)
        print("solo que usted mas.")
        if variable > 5:
            time.sleep(2)
            print("pero hay un chance...que podria cambiar su destino.")
            time.sleep(2)
            print("pero eso lo determinas usted.")
        elif variable < 5:
            time.sleep(2)
            print("ofresco mis simpatias...")
    elif calcFinal == 12:
        time.sleep(5)
        print("Interesante...muy interesante.")
        time.sleep(2)
        print("Su futuro es..")
        time.sleep(2)
        print("dificil de predecir.")
        if variable > 5:
            time.sleep(2)
            print("me emociona ver..")
            time.sleep(2)
            print("donde terminaras.")
        elif variable < 5:
            time.sleep(2)
            print("Sera que es dificil predecir...")
            time.sleep(2)
            print("o simplemente...")
            time.sleep(2)
            winsound.PlaySound("weird.wav",winsound.SND_FILENAME)
            print("¿no existe...futuro que predecir...?")
    elif calcFinal > 12:
        print("Su futuro...se ve brillante.")
        time.sleep(2)
        print("Puedes esperar cosas buenas.")
        if variable > 5:
            time.sleep(2)
            print("Pero no se confie...")
            time.sleep(2)
            print("un paso equivocado puede digamos...")
            time.sleep(2)
            print("alterar todo.")
        elif variable < 5:
            time.sleep(2)
            print("Al parecer...su futuro brilla como una estrella.")
            time.sleep(2)
            print("Vuele alto...¿si?")
            print(emoji.emojize(":sparkles:"))
    time.sleep(10)
    print("¿Hm...sigue aqui..?")
    time.sleep(2)
    if calcFinal == 12:
        print("¿Acaso quiere cambiar su \"futuro \"...?")
    else:
        print("¿Acaso quiere cambiar su futuro...?")
    pregunta = str(input("Y o N: "))
if pregunta == "N" or pregunta == "n":
    if calcFinal == 12:
        print("Disfrute el \"futuro\"...")
    else:
        print("Disfrute el futuro...")

