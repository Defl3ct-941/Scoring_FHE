"""Live coding de l'exercice 7 (chiffrer et déchiffrer avec Paillier). Voir commun.py pour l'usage."""

from commun import Exo, remplace

e = Exo(7, "ex7_paillier_enc_dec", "Chiffrer et déchiffrer avec Paillier",
        "Prochain exercice : ex8, calculer sur des chiffrés.")

T1 = "    # TODO: implémentez la formule de chiffrement\n    raise NotImplementedError"
T2 = "    # TODO: implémentez la formule de déchiffrement, puis la correction m > n//2\n    raise NotImplementedError"
CLES = '    n, n2 = pub["n"], pub["n2"]\n'
s_enc = remplace(e.stub, T1, CLES + "    m = m % n\n    return ((1 + m * n) % n2) * pow(r, n, n2) % n2")
s_dec = remplace(s_enc, T2, CLES + '    u = pow(c, priv["lam"], n2)\n    m = (_l(u, n) * priv["mu"]) % n\n    return m')
s_ok = remplace(s_dec, "% n\n    return m", "% n\n    if m > n // 2:\n        m -= n\n    return m")
N = 1009 * 1013
assert N == 1022117 and N // 2 == 511058 and N - 5 == 1022112  # nombres affichés

ENONCE = ("Ce que demande l'énoncé", [
    "encrypt(pub, m, r) :",
    "`c = (1 + m*n) * r**n  mod n²`",
    "decrypt(pub, priv, c) :",
    "`u = c**lam       mod n²\nm = L(u) * mu    mod n`",
    "Si m dépasse n/2, il représente un nombre négatif : on retire n.",
    "Les clés et la fonction L(u) = (u - 1) // n sont fournies."])

e.intro("Dans cette vidéo, on résout pas à pas l'exercice 7 de fhe-cli : chiffrer et déchiffrer avec Paillier.")
e.lire('"""', ["c = (1", "u = (c", "m = (L"], ENONCE, [
    "Les clés de l'exercice 6 sont prêtes. On chiffre maintenant un nombre entier, puis on le retrouve.",
    "Le chiffrement utilise un nombre aléatoire, r. Grâce à lui, le même message donne "
    "un chiffré différent à chaque fois."])
e.lire("Représentation symétrique", ["Représentation symétrique", "n/2", "m -= n", "- encrypt", "- decrypt"], ENONCE, [
    "Autre point important : un score peut être négatif. Par convention, les valeurs au-dessus de n sur 2 "
    "représentent des nombres négatifs."])
e.terminal(2, "Lancer les vérifications", e.stub, "0/3", ("Partir des vérifications", [
    "3 vérifications : l'aller-retour, l'effet de l'aléa, et un nombre négatif.",
    "Pour l'instant : 0/3."]), [
    "On lance les vérifications : trois, toutes en échec pour l'instant."])
e.code(3, "Chiffrer", [s_enc], ["m = m % n", "(1 + m * n)"], ("Message et aléa", [
    "1 + m*n porte le message. C'est g**m modulo n², écrit sans puissance grâce à g = n + 1.",
    "r**n est le masque aléatoire.",
    "pow(r, n, n2) : la puissance modulaire de l'exercice 4.",
    "m % n place d'abord le message entre 0 et n - 1, même s'il est négatif."]), [
    "On ramène d'abord le message entre zéro et n moins 1.",
    "1 plus m fois n porte le message. C'est g puissance m, modulo n au carré, mais sans calculer de puissance : "
    "c'est l'intérêt d'avoir choisi g égal à n plus 1.",
    "On multiplie par r puissance n : c'est le masque aléatoire qui cache le message.",
    "On utilise le {pow|paou} de Python, qui fait le même calcul que notre fonction de l'exercice 4."],
    "def _l(")
e.code(4, "Déchiffrer", [s_dec], ['pow(c, priv["lam"]', "_l(u, n)"], ("Enlever le masque", [
    "Élever à la puissance lam fait disparaître l'aléa : r**(n*lam) vaut 1 modulo n².",
    "`u = 1 + m*lam*n   mod n²`",
    "L(u) retire le 1 et divise par n : il reste m*lam, modulo n.",
    "Multiplier par mu, l'inverse de lam, redonne m."]), [
    "Pour déchiffrer, on élève le chiffré à la puissance {lam|lamme}. L'aléa disparaît : "
    "sa contribution devient égale à 1.",
    "Il reste 1 plus m fois {lam|lamme} fois n. La fonction L enlève le 1 et divise par n.",
    "On obtient m fois {lam|lamme}. On multiplie par {mu|mu}, son inverse, et on retrouve m."],
    "def encrypt")
e.terminal(5, "Repérer l'oubli", s_dec, ["2/3", "[xx] negative number via symmetric representation"], (
    "-5 devient 1022112", [
        "Ici, n = 1009 * 1013 = 1022117.",
        "`-5 % n = 1022112`",
        "Modulo n, -5 et n - 5 sont le même nombre.",
        "Le déchiffrement est juste, mais on n'a pas appliqué la convention pour les négatifs."]), [
    "Deux sur trois. On attendait moins 5, on obtient {1 022 112|un million vingt-deux mille cent douze}.",
    "Le calcul est pourtant juste : modulo n, moins 5 et n moins 5 sont le même nombre.",
    "Il manque la convention de l'énoncé pour lire les nombres négatifs."])
e.code(6, "Retrouver le signe", [s_ok], ["n // 2", "m -= n"], ("Représentation symétrique", [
    "De 0 à n/2 : le nombre est positif.",
    "Au-dessus de n/2 : on retire n, il devient négatif.",
    "`1022112 > 511058\n1022112 - 1022117 = -5`",
    "Les messages doivent donc rester entre -n/2 et n/2."]), [
    "Si m dépasse la moitié de n, on retire n, et on retrouve le nombre négatif.",
    "Cela fixe une limite : les valeurs manipulées doivent rester entre moins n sur 2 et n sur 2. "
    "Avec un vrai n de 2048 bits, on a largement la place."],
    "def encrypt")
e.fin(7, s_ok, 3, [
    "La solution de référence est identique : la formule de chiffrement, celle de déchiffrement, "
    "et la correction du signe."],
    ("Même code", ["Même réduction de m modulo n.", "Mêmes formules.", "Même correction au-dessus de n // 2.",
                   "Seules différences : nos docstrings, gardées de l'énoncé."]))
e.recap([
    ("roundtrip small values", "u = c**lam, puis L(u) * mu"),
    ("different r give different ciphertexts", "pow(r, n, n2) : le masque aléatoire"),
    ("negative number via symmetric repr.", "if m > n // 2 : m -= n"),
], ["En résumé : le message est caché par un masque aléatoire, la clé privée retire ce masque, "
    "et une convention permet de lire les nombres négatifs.",
    "L'aléa est essentiel : sans lui, deux clients avec le même revenu auraient le même chiffré, et cela se verrait."])
e.ouverture("Et maintenant, calculer",
            "Le message est dans l'exposant : c = g^m · r^n.\n"
            "Multiplier deux chiffrés additionne donc les messages.\n"
            "C'est ce qui rend Paillier homomorphe.", [
    "Regardez où se trouve le message : dans l'exposant de g. "
    "Or, multiplier deux puissances, c'est additionner leurs exposants.",
    "C'est toute l'idée du chiffrement homomorphe de Paillier, et le sujet de l'exercice 8."])

if __name__ == "__main__":
    e.principal()
