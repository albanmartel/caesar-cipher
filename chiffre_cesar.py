#!/usr/bin/env python3
# -*- coding: utf8 -*-

"""
Script Python pour chiffrer et déchiffré à l'aide du chiffre de césar

FMS 2026

"""

import string
import sys
import argparse

ENCRYP_CHOICE = ["e", "encrypter", "encrypt", "encrypte"]
DECRYPT_CHOICE = ["d", "décrypter", "decrypter", "decrypte", "decrypt"]
ALPHABET = string.ascii_lowercase


def letter_shift(letter, key):
    shift_letter = None
    # Trouver l'indice correspondante à la lettre
    idx = ALPHABET.index(letter)
    # Trouver la lettre correspondante à l'indice décallé
    shift_letter = ALPHABET[(idx + key) % 26]

    return shift_letter


def character_shift(character, key):
    lower_ascii = string.ascii_lowercase
    upper_ascii = string.ascii_uppercase
    returned_char = None

    if character in lower_ascii:
        returned_char = letter_shift(character, key)
    elif character in upper_ascii:
        returned_char = letter_shift(character.lower(), key).upper()
    else:
        returned_char = character

    return returned_char


def control_txt(txt):
    inspect_txt = None

    if len(txt) == 0:
        print("Le texte est vide !")
        print("Fin du programme")
        sys.exit("Erreur texte vide")
    else:
        inspect_txt = txt

    return inspect_txt


def control_key(txt):
    returned_key = None
    # Pour le cas où c'est déjà un integer
    str_txt = str(txt)
    # Si l'entier entré n'est pas compris dans la plage
    # Il est transformé par le modulo pour y être
    if str_txt.isdigit():
        returned_key = int(txt) % 26
    else:
        print("La clef entrée n'est pas un chiffre !")
        print("Fin du programme")
        sys.exit("Erreur saisie clef")

    return returned_key


def control_choice(input_txt):
    choice = None
    if (
        len(input_txt) == 0
        or input_txt.lower() not in ENCRYP_CHOICE
        and input_txt.lower() not in DECRYPT_CHOICE
    ):
        print("La clef saisie est invalide !")
        print("Fin du programme")
        sys.exit("Erreur saisie choix chiffrer/dechiffrer")
    else:
        choice = input_txt

    return choice


def encrypt_txt(txt, key, choice):
    str = ""
    verified_text = control_txt(txt)
    verified_key = control_key(key)
    verified_choice = control_choice(choice)

    if verified_choice in ENCRYP_CHOICE:
        key_number = verified_key
    elif verified_choice in DECRYPT_CHOICE:
        key_number = -verified_key
    else:
        print("La clef saisie est invalide !")
        print("Fin du programme")
        sys.exit("Erreur saisie clef")

    for letter in verified_text:
        str += character_shift(letter, key_number)

    return str


def input_txt():
    txt = None
    print("Quel text voulez-vous encrypter ou decrypter ?")
    txt = None
    input_txt = input("Texte: ")
    txt = control_txt(input_txt)

    return txt


def input_key():
    key = None
    print("La clef est un entier entre 0 et 26 (0 et 26 non compris)")
    input_txt = input("clef: ")
    key = control_key(input_txt)

    return key


def input_choice():
    choice = None
    print("Voulez-vous décrypter ou encrypter ?")
    input_txt = input("Choix e(encrypter) /d(décrypter): ")
    choice = control_choice(input_txt)
    return choice


def result_presentation(text, text_shift):
    print("================================")
    print(f'Avant:\t"{text}"')
    print(f'Après:\t"{text_shift}"')
    print("================================")


def intelligent_parser(arguments):
    returned_arguments = None

    # Création d'un parseur avec une description
    parser = argparse.ArgumentParser(
        description="Ce script python de chiffrer et dechiffrer avec le chiffre de césar"
    )

    # Ajout d'argument avec un drapeau pour entrer le text_shift
    parser.add_argument(
        "-t", "--txt", required=True, help="Texte à convertir avec le chiffre de César"
    )

    # Ajout d'argument avec un drapeau pour entrer la clef
    # (Un entier entre 0 et 26, 0 et 26 non compris)
    parser.add_argument(
        "-k",
        "--key",
        required=True,
        help="Clef de chiffrement déchiffrement, c'est un entier entre 0 et 26, 0 et 26 non compris",
    )

    # Ajout d'argument avec un drapeau pour entrer le type de décallage
    # (Vers la droite ou vers la gauche)
    parser.add_argument(
        "-s",
        "--shift",
        required=True,
        help='Argument de chiffrement ou déchiffrement, "e" ou "encrypt" pour chiffrer, "d" ou "decrypt" pour déchiffrer',
    )

    returned_arguments = parser.parse_args(arguments[1:])

    return returned_arguments


def main(argv):
    # utilisation du parser intelligent : intelligent_parser
    parser_arguments = intelligent_parser(argv)

    if len(argv) == 1:
        text = input_txt()
        key = input_key()
        choice = input_choice()
    elif len(argv) == 7:
        text = parser_arguments.txt
        key = parser_arguments.key
        choice = parser_arguments.shift
    else:
        print("Il y a besoin d'utiliser 3 drapeaux")
        print("Au moins l'un des drapeaux manque !")
        parser_arguments.print_help()
        sys.exit("Erreur sur les drapeaux de argparse")

    text_shift = encrypt_txt(text, key, choice)
    result_presentation(text, text_shift)


if __name__ == "__main__":
    main(sys.argv)
    sys.exit(0)
