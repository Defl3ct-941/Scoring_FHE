"""Live coding de l'exercice 2 (XOR et malléabilité). Voir commun.py pour l'usage."""

from commun import Exo, remplace

e = Exo(2, "ex2_xor_malleability", "XOR et malléabilité", "Prochain exercice : ex3, le chiffrement authentifié.")

T1 = '    """XOR octet par octet. `a` et `b` ont la même longueur."""\n'
T2 = '    """Chiffre `message` en le XORant avec `key` répétée."""\n'
FIN = "    # TODO: implémentez cette fonction\n    raise NotImplementedError"
s_xor = remplace(e.stub, T1 + FIN, T1 + "    return bytes(x ^ y for x, y in zip(a, b))")
s_naif = remplace(s_xor, T2 + "    # TODO: implémentez cette fonction (réutilisez xor_bytes)\n    raise NotImplementedError",
                  T2 + "    return xor_bytes(message, key)")
s_reveal = remplace(s_naif, FIN, "    return xor_bytes(c1, c2)")
s_rep = remplace(s_reveal, "    return xor_bytes(message, key)",
                 "    repeated_key = (key * (len(message) // len(key) + 1))[: len(message)]\n"
                 "    return xor_bytes(message, repeated_key)")
s_vide = remplace(s_rep, "    repeated_key", '    if not key:\n        raise ValueError("key must not be empty")\n    repeated_key')

ENONCE = ("Ce que demande l'énoncé", [
    "xor_bytes(a, b) : XOR octet par octet de deux suites de même longueur.",
    "xor_encrypt(message, key) : XOR avec la clé répétée pour couvrir tout le message.",
    "reveal_xor_of_plaintexts(c1, c2) : retrouver le XOR des deux messages, sans la clé.",
    "xor_decrypt est déjà fournie : le XOR est son propre inverse.",
    "`(m ^ k) ^ k == m`"])

e.intro("Dans cette vidéo, on résout pas à pas l'exercice 2 de fhe-cli : le XOR, et ce qu'on appelle la malléabilité.")
e.lire('"""', ["XOR k", "two-time pad"], ENONCE, [
    "Le XOR combine deux octets bit à bit. Sa propriété clé : appliquer deux fois la même clé redonne le message.",
    "Chiffrer et déchiffrer sont donc la même opération.",
    "C'est aussi ce qui le rend dangereux quand on réutilise une clé. L'exercice va nous le faire démontrer."])
e.lire("À implémenter", ["- xor_bytes", "- xor_encrypt", "- reveal_xor"], ENONCE, [
    "Trois fonctions à écrire : {xor_bytes|X or baïtse}, {xor_encrypt|X or encrypte}, "
    "et {reveal_xor_of_plaintexts|rivil X or}, qui joue le rôle de l'attaquant."])
e.terminal(2, "Lancer les vérifications", e.stub, "0/4", ("Partir des vérifications", [
    "4 vérifications cachées : le XOR de base, l'aller-retour, la répétition de la clé et l'attaque.",
    "Pour l'instant : 0/4."]), [
    "On lance d'abord les vérifications : quatre, toutes en échec, puisque rien n'est encore écrit."])
e.code(3, "XOR octet par octet", [s_xor], ["return bytes"], ("La brique de base", [
    "zip(a, b) parcourt les deux suites en parallèle.",
    "x ^ y fait le XOR de deux octets : un bit vaut 1 si les deux bits diffèrent.",
    "`0x00 ^ 0xff == 0xff\n0x41 ^ 0x41 == 0x00`",
    "bytes(...) rassemble les résultats en une suite d'octets."]), [
    "On commence par la brique de base. zip parcourt les deux suites en parallèle, octet par octet.",
    "Le chapeau de Python fait le XOR de deux octets : un bit du résultat vaut 1 quand les deux bits sont différents.",
    "Deux octets identiques donnent donc zéro. Retenez ce point : c'est lui qui permettra l'attaque."],
    "# I AM NOT DONE")
e.code(4, "Chiffrer et attaquer", [s_naif, s_reveal], ["return xor_bytes"], ("Deux appels à xor_bytes", [
    "Première idée pour chiffrer : le XOR du message et de la clé.",
    "Pour l'attaque, on fait le XOR des deux chiffrés :",
    "`c1 ^ c2\n= (p1 ^ k) ^ (p2 ^ k)\n= p1 ^ p2`",
    "La clé apparaît deux fois, donc elle s'annule."]), [
    "Pour chiffrer, première idée : le XOR du message avec la clé, tout simplement.",
    "Pour l'attaque, on fait le XOR des deux chiffrés. La clé est présente dans les deux, donc elle s'annule.",
    "Il reste le XOR des deux messages en clair, obtenu sans jamais connaître la clé. Une seule ligne suffit."],
    "def xor_encrypt")
e.terminal(5, "Repérer l'erreur", s_reveal, ["2/4", "[xx] key is repeated", "[ok] two time pad attack"], (
    "zip s'arrête trop tôt", [
        "zip s'arrête à la fin de la suite la plus courte.",
        "Si la clé est plus courte que le message, la fin du message est perdue.",
        "`clé      : 6 octets\nmessage  : 11 octets\nchiffré  : 6 octets`",
        "L'attaque passe déjà : dans ce test, la clé est aussi longue que les messages."]), [
    "Deux vérifications sur quatre. L'attaque fonctionne, mais l'aller-retour et la répétition de la clé échouent.",
    "La cause : zip s'arrête à la fin de la suite la plus courte. "
    "Avec une clé de 6 octets, un message de 11 octets est coupé.",
    "L'énoncé demandait bien de répéter la clé pour couvrir tout le message."])
e.code(6, "Répéter la clé", [s_rep], ["repeated_key"], ("Couvrir tout le message", [
    "len(message) // len(key) + 1 : assez de répétitions pour dépasser la longueur du message.",
    "[: len(message)] coupe exactement à la bonne longueur.",
    '`clé "ab", message "1234"\n"ab" * 3   -> "ababab"\n[:4]       -> "abab"`']), [
    "On répète la clé. La division entière, plus un, garantit assez de répétitions, quelle que soit la longueur.",
    "Puis on coupe exactement à la longueur du message.",
    "Exemple avec la clé {« ab »|A B} et un message de 4 octets : trois répétitions, coupées à 4 octets."],
    "def xor_encrypt")
e.code(6, "Refuser une clé vide", [s_vide], ["if not key", "raise ValueError"], ("Un cas limite", [
    "Avec une clé vide, len(key) vaut 0 : la division échouerait.",
    "On lève une erreur explicite plutôt qu'un ZeroDivisionError.",
    "Aucune vérification ne teste ce cas, mais la solution de référence le traite."]), [
    "Dernier détail : avec une clé vide, on diviserait par zéro. On préfère lever une erreur claire.",
    "Aucune vérification ne teste ce cas, mais c'est une bonne habitude, et la solution de référence le fait aussi."],
    "def xor_encrypt")
e.fin(7, s_vide, 4, [
    "La solution de référence est la même : le XOR avec zip, la clé répétée puis coupée, "
    "et l'attaque en une ligne."],
    ("Même code", ["Même XOR avec zip.", "Même clé répétée, même refus de la clé vide.",
                   "Même attaque en une ligne.", "Seules différences : nos docstrings, gardées de l'énoncé."]))
e.recap([
    ("xor bytes basic", "bytes(x ^ y for x, y in zip(a, b))"),
    ("encrypt decrypt roundtrip", "le XOR est son propre inverse"),
    ("key is repeated", "clé répétée, puis coupée à len(message)"),
    ("two time pad attack", "xor_bytes(c1, c2) : la clé s'annule"),
], ["En résumé : le XOR est son propre inverse, la clé doit couvrir tout le message, "
    "et une clé réutilisée s'annule quand on combine deux chiffrés."])
e.ouverture("Malléabilité subie ou choisie",
            "Avec le XOR, agir sur les chiffrés révèle de l'information : c'est une faille.\n"
            "Le FHE rend le chiffré malléable exprès, pour des opérations choisies,\n"
            "avec une sécurité ramenée à des problèmes réputés difficiles.", [
    "Un chiffré qu'on peut manipuler sans la clé est dit malléable. Ici, cette propriété est une faille.",
    "Le chiffrement homomorphe la rend volontaire : on choisit les opérations permises sur les chiffrés, "
    "et la sécurité repose sur des problèmes mathématiques réputés difficiles.",
    "Dans l'exercice 3, on verra l'approche inverse : un chiffrement qui refuse toute modification."])

if __name__ == "__main__":
    e.principal()
