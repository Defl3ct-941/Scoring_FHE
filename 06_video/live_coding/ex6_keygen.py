"""Live coding de l'exercice 6 (clés de Paillier). Voir commun.py pour l'usage."""

from commun import Exo, remplace

e = Exo(6, "ex6_paillier_keygen", "Générer des clés Paillier",
        "Prochain exercice : ex7, chiffrer et déchiffrer avec Paillier.")

FIN = "    # TODO: calculez n, g, lam, mu et renvoyez (public_key, private_key)\n    raise NotImplementedError"
s_pub = remplace(e.stub, FIN, '    n = p * q\n    g = n + 1\n    public_key = {"n": n, "g": g, "n2": n * n}\n'
                              "    return public_key, {}")
s_priv = remplace(s_pub, '    public_key = {"n"', "    lam = (p - 1) * (q - 1)\n    mu = _mod_inverse(lam, n)\n"
                                                  '    public_key = {"n"')
s_ok = remplace(s_priv, "    return public_key, {}", '    private_key = {"lam": lam, "mu": mu}\n'
                                                     "    return public_key, private_key")
assert 61 * 53 == 3233 and 60 * 52 == 3120 and 3120 * 2718 % 3233 == 1 and 3233 ** 2 == 10452289  # exemple affiché

ENONCE = ("Ce que demande l'énoncé", [
    "generate_keypair(p, q), à partir de deux nombres premiers.",
    "Clé publique : n, g et n².",
    "Clé privée : lam et mu.",
    "_extended_gcd et _mod_inverse sont fournies : c'est le travail de l'exercice 5."])

e.intro("Dans cette vidéo, on résout pas à pas l'exercice 6 de fhe-cli : générer une paire de clés Paillier.")
e.lire('"""', ["ADDITIONNER", "somme pondérée"], ENONCE, [
    "Le chiffrement de Paillier date de 1999. Sa force : on peut additionner deux messages chiffrés "
    "sans les déchiffrer.",
    "C'est ce qu'il faut pour un score de crédit, qui est une somme pondérée."])
e.lire("À implémenter", ["n   = p", "g   = n", "lam = ", "mu  = ", "public_key", "private_key"], ENONCE, [
    "On part de deux nombres premiers, p et q. L'énoncé donne les formules des deux clés.",
    "La clé publique sert à chiffrer, la clé privée à déchiffrer."])
e.terminal(2, "Lancer les vérifications", e.stub, "0/3", ("Partir des vérifications", [
    "3 vérifications : la clé publique, la clé privée, puis un autre couple de nombres premiers.",
    "Pour l'instant : 0/3."]), [
    "On lance les vérifications : trois, toutes en échec pour l'instant."])
e.code(3, "La clé publique", [s_pub], ["n = p * q", "g = n + 1", "public_key", "return public_key"], (
    "Ce que tout le monde connaît", [
        "n = p * q : facile à calculer, mais retrouver p et q à partir de n est réputé très difficile si n est grand.",
        "g = n + 1 : le choix le plus simple, qui accélérera le chiffrement.",
        "n2 = n * n : les chiffrés vivent modulo n².",
        "On renvoie provisoirement une clé privée vide."]), [
    "On commence par la clé publique. n est le produit des deux nombres premiers.",
    "Le multiplier est facile. Retrouver p et q à partir de n est réputé très difficile quand n est grand : "
    "la sécurité en dépend.",
    "g vaut n plus 1, le choix le plus simple. Et on garde n au carré, car les calculs sur les chiffrés "
    "se font modulo n au carré.",
    "Pour tester tout de suite, on renvoie provisoirement une clé privée vide."],
    "def generate_keypair")
e.terminal(4, "Vérifier par étapes", s_pub, ["1/3", "[ok] public key values", "KeyError"], ("Une étape validée", [
    "La clé publique est correcte.",
    "KeyError sur 'lam' et 'mu' : il manque la clé privée, c'est attendu.",
    "Tester à chaque étape permet de savoir tout de suite d'où vient une erreur."]), [
    "La clé publique est validée. Les deux autres vérifications cherchent {lam|lamme} et {mu|mu}, qui n'existent pas encore : "
    "c'est attendu.",
    "Avancer par petites étapes permet de savoir tout de suite d'où vient une erreur."])
e.code(5, "La clé privée", [s_priv, s_ok], ["lam =", "mu =", "private_key"], ("Ce que seul le client garde", [
    "lam = (p - 1) * (q - 1) : l'indicatrice d'Euler de n. Il faut connaître p et q pour la calculer.",
    "mu : l'inverse de lam modulo n. Il servira à « diviser » par lam au déchiffrement.",
    "`p = 61, q = 53\nn = 3233\nlam = 60 * 52 = 3120\nmu = 2718\n3120 * 2718 % 3233 = 1`"]), [
    "Côté privé, {lam|lamme} est le produit de p moins 1 par q moins 1 : c'est l'indicatrice d'Euler de n.",
    "Pour la calculer, il faut connaître p et q. C'est pour cela que ces deux nombres doivent rester secrets.",
    "{mu|mu} est l'inverse de {lam|lamme} modulo n. On réutilise directement la fonction de l'exercice 5.",
    "Il servira à annuler le facteur {lam|lamme} qui apparaît pendant le déchiffrement.",
    "Exemple avec 61 et 53 : n vaut 3233, {lam|lamme} vaut 3120, et {mu|mu} vaut 2718."],
    "def generate_keypair")
e.fin(6, s_ok, 3, [
    "La solution de référence est identique : les quatre formules de l'énoncé, puis les deux dictionnaires."],
    ("Même code", ["Mêmes formules, dans le même ordre.", "Mêmes dictionnaires.",
                   "Seules différences : nos docstrings, gardées de l'énoncé."]))
e.recap([
    ("public key values", "n = p * q, g = n + 1, n2 = n * n"),
    ("private key values", "lam = (p - 1) * (q - 1), mu inverse de lam"),
    ("keys are consistent for other primes", "les formules marchent aussi pour 61 et 53"),
], ["En résumé : n, g et n au carré sont publics. {lam|Lamme} et {mu|mu}, qui dépendent de p et q, restent secrets.",
    "L'article d'origine utilise le plus petit commun multiple à la place de ce produit. "
    "Avec g égal à n plus 1, le déchiffrement donne le même résultat."])
e.ouverture("Qui garde quoi ?",
            "Le client garde la clé privée.\n"
            "Le serveur ne reçoit que la clé publique et les données chiffrées.\n"
            "Les nombres premiers de l'exercice sont minuscules :\n"
            "en pratique, n fait au moins 2048 bits.", [
    "Dans notre scénario de scoring, le client garde la clé privée. Le serveur ne reçoit que la clé publique "
    "et des données chiffrées.",
    "Attention, les nombres premiers de l'exercice sont minuscules. En pratique, n fait au moins 2048 bits.",
    "Dans l'exercice 7, on utilise ces clés pour chiffrer et déchiffrer."])

if __name__ == "__main__":
    e.principal()
