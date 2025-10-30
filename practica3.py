#pedimos al usuario que introduzca una frase
frase = input("Introduzca una frase:")

#separamos la frase para hacerla una lista
lista = frase.split()

#reversa de la lista
reversa = reversed(lista)

#volvemos a unir la frase a partir de la reversa
#con join antes del punto solo valen comillas
union = " ".join(reversa)

print(union)









