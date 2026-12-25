"""Live coding de l'exercice 5 (PGCD étendu et inverse modulaire). Voir commun.py pour l'usage."""

from commun import Exo, remplace

e = Exo(5, "ex5_modinv", "PGCD étendu et inverse modulaire",
        "Prochain exercice : ex6, les clés de Paillier.")

T1 = "    # TODO: implémentez la récursion décrite ci-dessus\n    raise NotImplementedError"
T2 = "    # TODO: réutilisez extended_gcd pour calculer l'inverse\n    raise NotImplementedError"
s_base = remplace(e.stub, T1, "    if b == 0:\n        return a, 1, 0")
s_rec = remplace(s_base, "        return a, 1, 0", "        return a, 1, 0\n    g, x1, y1 = extended_gcd(b, a % b)\n"
                                                   "    return g, y1, x1 - (a // b) * y1")
s_naif = remplace(s_rec, T2, "    g, x, _ = extended_gcd(a, mod)\n    return x % mod")
s_ok = remplace(s_naif, "    return x % mod", "    if g != 1:\n"
                "        raise ValueError(f\"{a} n'a pas d'inverse modulo {mod} (pgcd={g})\")\n    return x % mod")
assert 35 * 1 + 15 * -2 == 5 and 17 * -2 + 5 * 7 == 1 and 17 * 3 % 5 == 1 and 6 * -1 + 9 == 3  # exemples affichés
assert not any(6 * x % 9 == 1 for x in range(9))

ENONCE = ("Ce que demande l'énoncé", [
    "extended_gcd(a, b) : le pgcd g, et x, y tels que a*x + b*y == g.",
    "mod_inverse(a, mod) : l'entier x tel que (a * x) % mod == 1.",
    "Lever ValueError si l'inverse n'existe pas.",
    "Renvoyer un résultat entre 0 et mod - 1."])

e.intro("Dans cette vidéo, on résout pas à pas l'exercice 5 de fhe-cli : le PGCD étendu et l'inverse modulaire.")
e.lire('"""', ["multiplier par un inverse", "l'entier x", "premiers entre eux"], ENONCE, [
    "Pour déchiffrer, Paillier a besoin de diviser modulo n. Or, modulo un nombre, on ne divise pas : "
    "on multiplie par un inverse.",
    "L'inverse de a est le nombre x tel que a fois x donne 1 modulo {mod|mode}.",
    "Il n'existe que si a et {mod|mode} n'ont aucun diviseur commun, à part 1."])
e.lire("À implémenter", ["- extended_gcd", "- mod_inverse", "ValueError"], ENONCE, [
    "On l'obtient avec l'algorithme d'Euclide étendu. En plus du PGCD, il calcule deux coefficients, x et y, "
    "dits de Bézout."])
e.terminal(2, "Lancer les vérifications", e.stub, "0/4", ("Partir des vérifications", [
    "4 vérifications : l'identité de Bézout, l'inverse comparé à celui de Python, un module comme dans Paillier, "
    "et le cas sans inverse.",
    "Pour l'instant : 0/4."]), [
    "On lance les vérifications : quatre, toutes en échec pour l'instant."])
e.code(3, "Le PGCD étendu", [s_base, s_rec], ["b == 0", "return a, 1, 0", "extended_gcd(b", "return g, y1"], (
    "Récursion d'Euclide", [
        "Cas d'arrêt : pgcd(a, 0) = a, et a*1 + 0*0 = a.",
        "Sinon, pgcd(a, b) = pgcd(b, a % b).",
        "On connaît x1, y1 pour (b, a % b) :",
        "`b*x1 + (a % b)*y1 = g`",
        "Or a % b = a - (a // b)*b. On regroupe :",
        "`a*y1 + b*(x1 - (a//b)*y1) = g`"]), [
    "Cas d'arrêt : si b vaut zéro, le PGCD est a, avec les coefficients 1 et 0.",
    "Sinon, on applique Euclide : le PGCD de a et b est celui de b et du reste de a par b.",
    "L'appel récursif donne les coefficients pour ce couple plus petit. Il faut les ramener à a et b.",
    "On remplace le reste par a moins le quotient fois b, et on regroupe. Le coefficient de a devient {y1|y un}, "
    "celui de b devient {x1|x un} moins le quotient fois {y1|y un}.",
    "Exemple : 35 et 15 donnent 5, avec 1 et moins 2. En effet, 35 moins 30 font 5."],
    "# I AM NOT DONE")
e.code(4, "L'inverse modulaire", [s_naif], ["extended_gcd(a, mod)", "return x % mod"], ("De Bézout à l'inverse", [
    "Si g vaut 1 : a*x + mod*y = 1.",
    "Modulo mod, le second terme disparaît : a*x = 1. Donc x est l'inverse.",
    "`17 * (-2) + 5 * 7 = 1\n-2 % 5 = 3\n17 * 3 = 51, et 51 % 5 = 1`",
    "x % mod ramène un x négatif entre 0 et mod - 1."]), [
    "Si le PGCD vaut 1, on a a fois x, plus {mod|mode} fois y, égal à 1.",
    "Modulo {mod|mode}, le second terme disparaît. Il reste a fois x égal à 1 : x est l'inverse cherché.",
    "x peut être négatif. Le modulo final le ramène dans le bon intervalle : pour 17 modulo 5, moins 2 devient 3."],
    "def mod_inverse")
e.terminal(5, "Repérer l'oubli", s_naif, ["3/4", "[xx] mod inverse raises when not coprime"], ("Un inverse qui n'existe pas", [
    "mod_inverse(6, 9) renvoie un nombre, alors qu'aucun inverse n'existe.",
    "`6*(-1) + 9*1 = 3, pas 1`",
    "Les multiples de 6 modulo 9 valent 0, 3 ou 6 : jamais 1.",
    "Une erreur silencieuse, dangereuse en cryptographie."]), [
    "Trois sur quatre. La dernière vérification demande l'inverse de 6 modulo 9, qui n'existe pas.",
    "Leur PGCD vaut 3. Les multiples de 6 modulo 9 donnent 0, 3 ou 6, jamais 1.",
    "Notre code renvoie quand même un nombre, sans prévenir. C'est le pire type d'erreur : le calcul continue, "
    "avec un résultat faux."])
e.code(6, "Refuser l'impossible", [s_ok], ["g != 1", "raise ValueError"], ("Vérifier le pgcd", [
    "g est déjà calculé : il suffit de le comparer à 1.",
    "Sinon, on lève ValueError, comme le demande l'énoncé.",
    "Le message indique le pgcd : il explique pourquoi l'inverse n'existe pas."]), [
    "Le PGCD est déjà calculé : s'il est différent de 1, on lève une {ValueError|valiou error}, "
    "avec un message qui dit pourquoi."],
    "def mod_inverse")
e.fin(7, s_ok, 4, [
    "La solution de référence est identique : la récursion d'Euclide, le contrôle du PGCD, puis le modulo final."],
    ("Même code", ["Même récursion.", "Même contrôle du pgcd, même message d'erreur.", "Même x % mod à la fin.",
                   "Seules différences : nos docstrings, gardées de l'énoncé."]))
e.recap([
    ("extended gcd bezout identity", "return g, y1, x1 - (a // b) * y1"),
    ("mod inverse matches builtin", "x de Bézout, réduit modulo mod"),
    ("mod inverse paillier like modulus", "valable dès que le pgcd vaut 1"),
    ("mod inverse raises when not coprime", "if g != 1 : raise ValueError"),
], ["En résumé : Euclide étendu fournit l'inverse, à condition que le PGCD soit égal à 1.",
    "Une remarque : aucune vérification n'exige que le résultat soit positif. C'est l'énoncé qui le demande, "
    "d'où le modulo final."])
e.ouverture("Prêts pour Paillier",
            "Puissance modulaire et inverse modulaire :\n"
            "ces deux briques suffisent pour construire les clés,\n"
            "chiffrer, déchiffrer et calculer avec Paillier.", [
    "Avec la puissance modulaire et l'inverse modulaire, on a tout le nécessaire pour construire Paillier.",
    "On commence dans l'exercice 6, avec la génération des clés."])

if __name__ == "__main__":
    e.principal()
