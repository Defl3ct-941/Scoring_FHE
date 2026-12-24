"""Live coding de l'exercice 8 (propriétés homomorphes de Paillier). Voir commun.py pour l'usage."""

from commun import Exo, remplace

e = Exo(8, "ex8_paillier_homomorphic", "Calculer sur des chiffrés",
        "Prochain exercice : ex9, un score bancaire complet.")

T1 = "    # TODO: implémentez l'addition homomorphe\n    raise NotImplementedError"
T2 = "    # TODO: implémentez la multiplication par un scalaire (gérez k négatif)\n    raise NotImplementedError"
s_faux = remplace(e.stub, T1, '    return (c1 + c2) % pub["n2"]')
s_add = remplace(s_faux, "(c1 + c2)", "(c1 * c2)")
s_pos = remplace(s_add, T2, '    n2 = pub["n2"]\n    if k >= 0:\n        return pow(c, k, n2)')
s_ok = remplace(s_pos, "        return pow(c, k, n2)", "        return pow(c, k, n2)\n    return pow(_mod_inverse(c, n2), -k, n2)")
assert 2 * 100 - 5 * 20 - 10 * 3 == 70  # exemple affiché

ENONCE = ("Ce que demande l'énoncé", [
    "add_encrypted : obtenir E(a + b) à partir de E(a) et E(b).",
    "mul_by_scalar : obtenir E(k * a) à partir de E(a) et d'un nombre k en clair, positif ou négatif.",
    "Le tout sans déchiffrer.",
    "Clés, chiffrement et déchiffrement sont fournis."])

e.intro("Dans cette vidéo, on résout pas à pas l'exercice 8 de fhe-cli : calculer sur des données chiffrées "
        "avec Paillier.")
e.lire('"""', ["additionner deux", "multiplier un", "bias +"], ENONCE, [
    "C'est le cœur du sujet : faire des calculs sur des nombres chiffrés, sans jamais les déchiffrer.",
    "Deux opérations : additionner deux chiffrés, et multiplier un chiffré par un nombre en clair.",
    "Avec elles, on peut déjà calculer une somme pondérée, donc un score linéaire."])
e.lire("Les propriétés", ["- Addition", "- Multiplication", "si k"], ENONCE, [
    "L'énoncé donne les propriétés. On va surtout comprendre pourquoi elles fonctionnent."])
e.terminal(2, "Lancer les vérifications", e.stub, "0/5", ("Partir des vérifications", [
    "5 vérifications : deux sur l'addition, deux sur la multiplication, et une somme pondérée complète.",
    "Pour l'instant : 0/5."]), [
    "On lance les vérifications : cinq, toutes en échec pour l'instant."])
e.code(3, "Additionner : première idée", [s_faux], ["c1 + c2"], ("L'intuition trompeuse", [
    "Pour additionner les messages, on additionne les chiffrés ?",
    "C'est naturel, mais regardons ce que contient un chiffré :",
    "`c = (1 + m*n) * r**n  mod n²`",
    "Le message est mêlé au masque r**n."]), [
    "Pour additionner deux messages, le premier réflexe serait d'additionner les deux chiffrés. Essayons."],
    "def add_encrypted")
e.terminal(4, "Constater l'échec", s_faux, ["[xx] homomorphic addition\n", "[ok] homomorphic addition is commutative", "1/5"], (
    "La somme n'a pas de sens", [
        "3 + 5 devrait donner 8 : le résultat n'a rien à voir.",
        "Les deux masques sont différents : la somme des chiffrés ne se déchiffre pas en somme des messages.",
        "La commutativité passe quand même : c1 + c2 = c2 + c1, même quand le résultat est faux."]), [
    "Ça ne marche pas : le chiffré de 3 plus le chiffré de 5 ne donne pas 8, mais un nombre sans rapport.",
    "La vérification de commutativité passe quand même : l'ordre ne change rien, même quand le résultat est faux. "
    "Un seul test au vert ne prouve donc pas que le code est juste."])
e.code(5, "Multiplier les chiffrés", [s_add], ["c1 * c2"], ("Pourquoi multiplier", [
    "`(1 + a*n) * (1 + b*n)\n= 1 + (a+b)*n + a*b*n²\n= 1 + (a+b)*n      mod n²`",
    "Le terme en n² disparaît modulo n².",
    "Les masques se combinent :",
    "`r1**n * r2**n = (r1*r2)**n`",
    "On obtient un chiffré valide de a + b."]), [
    "Il faut multiplier les chiffrés. Regardons pourquoi.",
    "En développant, on obtient 1, plus a plus b fois n, plus un terme en n au carré. "
    "Modulo n au carré, ce dernier terme disparaît.",
    "Les masques aléatoires se combinent en un nouveau masque. Le résultat est donc un vrai chiffré de a plus b.",
    "Multiplier les chiffrés revient à additionner les messages."],
    "def add_encrypted")
e.code(6, "Multiplier par un nombre", [s_pos, s_ok], ["k >= 0", "pow(c, k", "_mod_inverse(c"], ("Répéter l'addition", [
    "k fois a, c'est a additionné k fois : on multiplie donc c par lui-même k fois.",
    "`E(a) ** k  ->  E(k * a)`",
    "Si k est négatif, l'inverse de c modulo n² est un chiffré de -a.",
    "On l'élève à la puissance -k, qui est positive."]), [
    "Multiplier par k, c'est additionner k fois. On multiplie donc le chiffré par lui-même k fois : "
    "c'est une puissance.",
    "Si k est négatif, on passe par l'inverse modulaire du chiffré, qui est un chiffré de moins a.",
    "On l'élève ensuite à la puissance moins k, qui est positive. On retrouve ainsi les briques "
    "des exercices 4 et 5.",
    "Les poids négatifs sont indispensables : dans un score, l'endettement fait baisser la note."],
    "def add_encrypted")
e.fin(7, s_ok, 5, [
    "La solution de référence est identique : un produit pour l'addition, une puissance pour la multiplication, "
    "et l'inverse pour les nombres négatifs."],
    ("Même code", ["Même produit modulo n².", "Même puissance modulaire.", "Même passage par l'inverse si k < 0.",
                   "Seules différences : nos docstrings, gardées de l'énoncé."]))
e.recap([
    ("homomorphic addition", "(c1 * c2) % n2"),
    ("homomorphic addition is commutative", "le produit ne dépend pas de l'ordre"),
    ("mul by positive scalar", "pow(c, k, n2)"),
    ("mul by negative scalar", "l'inverse de c, à la puissance -k"),
    ("weighted sum like scoring", "2*100 - 5*20 - 10*3 = 70, sur des chiffrés"),
], ["En résumé : le produit des chiffrés additionne les messages, et la puissance les multiplie par un nombre connu.",
    "La dernière vérification combine les deux : une somme pondérée, avec des poids négatifs, "
    "calculée entièrement sur des chiffrés."])
e.ouverture("Partiellement homomorphe",
            "Paillier additionne les chiffrés, et les multiplie par un nombre connu.\n"
            "Mais il ne multiplie pas deux chiffrés entre eux.\n"
            "Pour additionner et multiplier sans restriction, il faut un schéma FHE.", [
    "Paillier a une limite : il ne sait pas multiplier deux messages chiffrés entre eux. "
    "On dit qu'il est partiellement homomorphe.",
    "Pour un score linéaire, où les poids sont connus du serveur, c'est suffisant. "
    "On le vérifie dans l'exercice 9."])

if __name__ == "__main__":
    e.principal()
