#dictio pour les lettre et chiffres 
#clé = caractère et valeur = caractere en morse
lettres_morses = {
    "a": ".-",
    "b": "-...",
    "c": "-.-.",
    "d": "-..",
    "e": ".",
    "f": "..-.",
    "g": "--.",
    "h": "....",
    "i": "..",
    "j": ".---",
    "k": "-.-",
    "l": ".-..",
    "m": "--",
    "n": "-.",
    "o": "---",
    "p": ".--.",
    "q": "--.-",
    "r": ".-.",
    "s": "...",
    "t": "-",
    "u": "..-",
    "v": "...-",
    "w": ".--",
    "x": "-..-",
    "y": "-.--",
    "z": "--..",

    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
    "0": "-----",
}
#partie pour un texte en morse
def texte_à_morse(texte):
    morse = " "
    for c in texte:
        morse += lettres_morses.get(c.lower(), " ") + " "
    return morse
#partie pour un morse en texte
def morse_à_texte(morse):
    texte = " "
    morse = morse.split(" ")
    for p in morse:
        for lettre, code in lettres_morses.items():
            if code == p:
                texte += lettre
    return texte