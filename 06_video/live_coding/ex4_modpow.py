"""Live coding de l'exercice 4 (exponentiation modulaire rapide). Voir commun.py pour l'usage."""

from commun import Exo, remplace

e = Exo(4, "ex4_modpow", "Exponentiation modulaire rapide", "Prochain exercice : ex5, l'inverse modulaire.")

FIN = "    # TODO: implémentez l'algorithme square-and-multiply décrit ci-dessus\n    raise NotImplementedError"
CARRE = "        base = (base * base) % mod\n"
MULT = "        if exp & 1:\n            result = (result * base) % mod\n"
s_init = remplace(e.stub, FIN, "    result = 1\n    base = base % mod\n    return result")
s_faux = remplace(s_init, "    return result", "    while exp > 0:\n" + CARRE + MULT + "        exp //= 2\n    return result")
s_sans = remplace(s_faux, CARRE + MULT, MULT)
s_ok = remplace(s_sans, MULT, MULT + CARRE)
assert (4 * 256) % 497 == 30 and (30 * 429) % 497 == 445 == pow(4, 13, 497)  # exemple affiché

ENONCE = ("Ce que demande l'énoncé", [
    "mod_pow(base, exp, mod) : calculer (base ** exp) % mod.",
    "Sans jamais calculer base ** exp en entier.",
    "Sans le pow à trois arguments de Python : c'est lui qu'on reconstruit.",
    "Méthode : « square-and-multiply », en lisant l'exposant bit par bit."])

e.intro("Dans cette vidéo, on résout pas à pas l'exercice 4 de fhe-cli : l'exponentiation modulaire rapide.")
e.lire('"""', ["exponentiation modulaire", "(base ** exp) % mod", "reposent dessus"], ENONCE, [
    "On quitte le chiffrement classique pour les briques mathématiques du chiffrement homomorphe.",
    "La première : calculer une puissance modulo un nombre. Paillier et RSA reposent dessus, "
    "avec des exposants de plusieurs centaines de chiffres."])
e.lire("À implémenter", ["result = 1", "si le bit", "base * base", "exp // 2"], ENONCE, [
    "Calculer d'abord la puissance entière est impossible en pratique : le nombre intermédiaire serait gigantesque.",
    "L'énoncé donne l'algorithme : on lit l'exposant bit par bit, et on réduit modulo {mod|mode} à chaque étape."])
e.terminal(2, "Lancer les vérifications", e.stub, "0/4", ("Partir des vérifications", [
    "4 vérifications : petites valeurs, exposant nul, valeurs aléatoires, très grands nombres.",
    "Pour l'instant : 0/4."]), [
    "On lance les vérifications : quatre, toutes en échec pour l'instant."])
e.code(3, "Préparer les variables", [s_init], ["result = 1", "base % mod"], ("Le point de départ", [
    "result = 1 : l'élément neutre de la multiplication.",
    "Si exp vaut 0, la boucle ne tourne pas et on renvoie 1 : c'est bien base ** 0.",
    "base % mod : on travaille tout de suite avec un petit nombre."]), [
    "Le résultat part de 1, l'élément neutre de la multiplication. Un exposant nul donnera donc directement 1.",
    "On réduit aussi la base modulo {mod|mode}, pour ne manipuler que des nombres petits."],
    "# I AM NOT DONE")
e.code(4, "Écrire la boucle", [s_faux], ["while", "exp & 1", "base * base", "result * base", "exp //= 2"], (
    "Lire l'exposant en binaire", [
        "`13 = 1101 en binaire\n4^13 = 4^8 * 4^4 * 4^1`",
        "exp & 1 lit le bit de poids faible.",
        "exp //= 2 passe au bit suivant.",
        "À chaque tour, base est élevée au carré.",
        "Si le bit vaut 1, on multiplie le résultat par base."]), [
    "L'idée : tout exposant est une somme de puissances de 2. 13, c'est 8 plus 4 plus 1.",
    "Il suffit donc d'élever la base au carré à chaque tour, et de ne garder que les puissances utiles.",
    "{exp & 1|exposant ette 1} lit le dernier bit de l'exposant. S'il vaut 1, on multiplie le résultat par la base.",
    "La division entière par 2 passe ensuite au bit suivant."],
    "def mod_pow")
e.terminal(5, "Repérer l'erreur", s_faux, ["1/4", "[ok] exponent zero", "[xx] small values"], (
    "Un carré trop tôt", [
        "On élève au carré avant de multiplier.",
        "Au premier tour, base vaut donc déjà base² au lieu de base.",
        "On calcule en fait base ** (2 * exp).",
        "Seul l'exposant nul passe : la boucle n'est pas exécutée."]), [
    "Une seule vérification sur quatre, celle de l'exposant nul, où la boucle ne tourne pas.",
    "Notre erreur est dans l'ordre : on met la base au carré avant de l'utiliser. "
    "Au premier tour, on multiplie donc déjà par le carré de la base.",
    "Toutes les puissances sont décalées d'un cran : on calcule la puissance avec un exposant doublé."])
e.code(6, "Remettre dans l'ordre", [s_sans, s_ok], ["result * base", "base * base"], (
    "Multiplier, puis mettre au carré", [
        "`4^13 mod 497\nbit  result  base\n 1      4      4\n 0      4     16\n 1     30    256\n 1    445    429`",
        "Chaque ligne : le bit lu, le résultat obtenu, la base utilisée.",
        "4 tours suffisent, au lieu de 12 multiplications."]), [
    "On déplace la mise au carré après la multiplication, comme dans l'énoncé.",
    "Vérifions avec 4 puissance 13 modulo 497. Les bits de 13, en partant de la droite, sont 1, 0, 1, 1.",
    "On multiplie au premier, au troisième et au quatrième tour. Le résultat passe de 4 à 30, puis à 445.",
    "Quatre tours pour un exposant de 13. Pour un exposant d'un milliard, il n'en faudrait qu'une trentaine."],
    "def mod_pow")
e.fin(7, s_ok, 4, [
    "La solution de référence est identique : multiplier si le bit vaut 1, mettre au carré, passer au bit suivant."],
    ("Même code", ["Même initialisation.", "Même ordre dans la boucle : multiplier, puis mettre au carré.",
                   "Seule différence : notre docstring, gardée de l'énoncé."]))
e.recap([
    ("small values", "multiplier avant de mettre au carré"),
    ("exponent zero", "result = 1"),
    ("matches builtin pow on random values", "exp & 1, puis exp //= 2"),
    ("large numbers like real crypto", "% mod à chaque étape"),
], ["En résumé : le résultat part de 1, on multiplie quand le bit vaut 1, puis on met la base au carré, "
    "en réduisant modulo {mod|mode} à chaque étape."])
e.ouverture("La brique de Paillier",
            "Chiffrer avec Paillier demande de calculer r puissance n, modulo n².\n"
            "En pratique, n fait au moins 2048 bits :\n"
            "sans cet algorithme, le calcul serait impossible.", [
    "Cette fonction est au cœur du chiffrement de Paillier, où l'exposant dépasse 2000 bits.",
    "Le nombre de tours dépend du nombre de bits de l'exposant, pas de sa valeur : "
    "c'est ce qui rend le calcul faisable.",
    "Dans l'exercice 5, on ajoute la deuxième brique : l'inverse modulaire."])

if __name__ == "__main__":
    e.principal()
