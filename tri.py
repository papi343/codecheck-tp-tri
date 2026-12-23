"""TP Tri — Manipulation et tri de listes en Python."""


def trier(liste: list[int]) -> list[int]:
    return sorted(liste)


def filtrer_pairs(liste: list[int]) -> list[int]:
    return [x for x in liste if x % 2 == 0]


def maximum(liste: list[int]) -> int:
    if not liste:
        raise ValueError("La liste ne doit pas être vide.")
    plus_grand = liste[0]
    for valeur in liste[1:]:
        if valeur > plus_grand:
            plus_grand = valeur
    return plus_grand
