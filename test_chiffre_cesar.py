#!/usr/bin/env python
# -*- coding: utf-8-*-
import pytest
from chiffre_cesar import letter_shift, character_shift, encrypt_txt


def test_letters_shift():
    assert letter_shift("a", 3) == "d"


def test_character_shift():
    assert character_shift(",", 3) == ","
    assert character_shift("a", 3) == "d"
    assert character_shift("A", 3) == "D"
    assert character_shift("4", 3) == "4"
    assert character_shift("é", 3) == "é"


def test_encrypt_txt():
    assert (
        encrypt_txt(
            "Ceci est un test d'encryptage dédié. 31 est le département de la Haute-Garonne",
            3,
            "e",
        )
        == "Fhfl hvw xq whvw g'hqfubswdjh géglé. 31 hvw oh gésduwhphqw gh od Kdxwh-Jdurqqh"
    )

    assert (
        encrypt_txt(
            "Fhfl hvw xq whvw g'hqfubswdjh géglé. 31 hvw oh gésduwhphqw gh od Kdxwh-Jdurqqh",
            3,
            "d",
        )
        == "Ceci est un test d'encryptage dédié. 31 est le département de la Haute-Garonne"
    )


def test_key_error_type():
    # On dit à pytest : "Le bloc de code suivant DOIT lever une SystemExit"
    with pytest.raises(SystemExit) as exc_info:
        encrypt_txt("Tata", "une_clef_invalide", "e")

    assert (
        exc_info
        == "<ExceptionInfo SystemExit('Erreur saisie clef')\"Erreur saisie clef\""
    )


def test_text_encrypt_error():
    # On dit à pytest : "Le bloc de code suivant DOIT lever une SystemExit"
    with pytest.raises(SystemExit) as exc_info:
        encrypt_txt("", "une_clef_invalide", "e")

    assert (
        exc_info
        == "<ExceptionInfo SystemExit('Erreur saisie clef')\"Erreur saisie clef\""
    )
