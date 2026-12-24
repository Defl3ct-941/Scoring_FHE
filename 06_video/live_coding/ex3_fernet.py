"""Live coding de l'exercice 3 (chiffrement authentifié avec Fernet). Voir commun.py pour l'usage."""

from commun import Exo, remplace

e = Exo(3, "ex3_fernet_tamper", "Chiffrement authentifié avec Fernet",
        "Prochain exercice : ex4, l'exponentiation modulaire rapide.")

FIN = "    # TODO: implémentez cette fonction\n    raise NotImplementedError"
D1 = '    """Chiffre `value` avec Fernet(key)."""\n'
D2 = '    """Déchiffre `token` avec Fernet(key)."""\n'
s_enc = remplace(e.stub, D1 + FIN, D1 + "    return Fernet(key).encrypt(value.encode())")
s_dec = remplace(s_enc, D2 + FIN, D2 + "    return Fernet(key).decrypt(token).decode()")
TRY = ("    try:\n        Fernet(key).decrypt({})\n        return False\n"
       "    except InvalidToken:\n        return True")
s_naif = remplace(s_dec, FIN, "    token[0] ^= 0xFF\n" + TRY.format("token"))
s_ok = remplace(s_naif, "    token[0] ^= 0xFF\n" + TRY.format("token"),
                "    data = bytearray(token)\n    data[0] ^= 0xFF\n    tampered = bytes(data)\n" + TRY.format("tampered"))

ENONCE = ("Ce que demande l'énoncé", [
    "encrypt_value : chiffrer une chaîne avec Fernet.",
    "decrypt_value : l'opération inverse, qui rend une chaîne.",
    "tamper_and_check : modifier un seul octet du chiffré, et renvoyer True si la falsification est détectée.",
    "Fernet = AES-128-CBC pour cacher, HMAC pour authentifier."])

e.intro("Dans cette vidéo, on résout pas à pas l'exercice 3 de fhe-cli : le chiffrement authentifié avec "
        "{Fernet|Fernette}.")
e.lire('"""', ["AES-128-CBC", "détecte et rejette"], ENONCE, [
    "Dans l'exercice 2, on pouvait manipuler un chiffré sans la clé. Ici, c'est l'inverse : "
    "toute falsification doit être détectée.",
    "{Fernet|Fernette} combine deux outils : AES cache le contenu, et un code d'authentification, le HMAC, "
    "prouve qu'il n'a pas changé."])
e.lire("À implémenter", ["- encrypt_value", "- decrypt_value", "- tamper_and_check"], ENONCE, [
    "Trois fonctions à écrire : chiffrer, déchiffrer, puis falsifier un octet et vérifier que c'est détecté."])
e.terminal(2, "Lancer les vérifications", e.stub, "0/3", ("Partir des vérifications", [
    "3 vérifications : l'aller-retour, le refus d'une mauvaise clé, la détection d'une falsification.",
    "Pour l'instant : 0/3."]), [
    "On lance les vérifications : trois, toutes en échec pour l'instant."])
e.code(3, "Chiffrer et déchiffrer", [s_enc, s_dec], ["return Fernet"], ("Texte et octets", [
    "Fernet travaille sur des octets, pas sur du texte.",
    "`value.encode()    str -> bytes\n....decode()      bytes -> str`",
    "Avec une mauvaise clé, decrypt lève InvalidToken : rien à ajouter de notre côté.",
    "Le chiffré produit s'appelle un token."]), [
    "{Fernet|Fernette} chiffre des octets. On convertit donc la chaîne avec {encode|enncode} avant de chiffrer.",
    "Au retour, on déchiffre, puis {decode|dicode} redonne une chaîne de caractères.",
    "Avec une mauvaise clé, la bibliothèque lève d'elle-même une exception. Il n'y a rien à ajouter."],
    "from cryptography")
e.code(4, "Falsifier un octet", [s_naif], ["0xFF", "try", "except", "return False", "return True"], (
    "Falsifier, puis observer", [
        "^= 0xFF inverse les 8 bits du premier octet.",
        "Si decrypt réussit, la falsification est passée inaperçue : False.",
        "Si InvalidToken est levée, elle est détectée : True.",
        "On n'attrape que InvalidToken, pas toutes les erreurs."]), [
    "Pour falsifier, on inverse tous les bits du premier octet, avec un XOR.",
    "Puis on tente de déchiffrer. Si ça marche, la falsification est passée inaperçue : on renvoie {False|folse}.",
    "Si l'exception {InvalidToken|Invalide Tokène} est levée, elle est détectée : on renvoie {True|trou}."],
    "def tamper_and_check")
e.terminal(5, "Repérer l'erreur", s_naif, ["2/3", "TypeError", "[xx] tampering is detected"], (
    "bytes est immuable", [
        "En Python, on ne peut pas modifier un objet bytes sur place.",
        "`token[0] ^= 0xFF\n-> TypeError`",
        "bytearray est sa version modifiable.",
        "L'énoncé donnait l'indice."]), [
    "Deux sur trois. L'erreur est une {TypeError|taïpe error} : en Python, un objet de type {bytes|baïtse} "
    "ne peut pas être modifié.",
    "Bon réflexe au passage : comme on n'attrape que {InvalidToken|Invalide Tokène}, cette erreur de code reste visible. "
    "Un except trop large l'aurait fait passer pour une falsification détectée."])
e.code(6, "Passer par un bytearray", [s_ok], ["bytearray", "data[0]", "tampered"], ("Copier, modifier, reconvertir", [
    "bytearray(token) crée une copie modifiable.",
    "data[0] ^= 0xFF inverse le premier octet.",
    "bytes(data) redonne un token, falsifié.",
    "Le token d'origine n'est pas touché."]), [
    "On copie donc le token dans un {bytearray|baïte arraï}, qui est modifiable, on inverse le premier octet, "
    "et on reconvertit en {bytes|baïtse}.",
    "C'est cette copie falsifiée qu'on essaie de déchiffrer. Le token d'origine reste intact."],
    "def tamper_and_check")
e.fin(7, s_ok, 3, [
    "La solution de référence est la même : {encode|enncode} et {decode|dicode} autour de {Fernet|Fernette}, "
    "puis la copie modifiable et le bloc {try except|traï except}."],
    ("Même code", ["Même conversion texte et octets.", "Même copie dans un bytearray.",
                   "Même exception ciblée : InvalidToken.",
                   "Seules différences : nos docstrings, gardées de l'énoncé."]))
e.recap([
    ("roundtrip", "encode() à l'aller, decode() au retour"),
    ("different keys cannot decrypt", "Fernet lève InvalidToken de lui-même"),
    ("tampering is detected", "bytearray, XOR 0xFF, except InvalidToken"),
], ["En résumé : on convertit entre texte et octets, la bibliothèque refuse une mauvaise clé, "
    "et la falsification se teste sur une copie modifiable.",
    "Une précision : ici, l'octet inversé rend le token illisible, il est donc rejeté dès la lecture. "
    "Quand la modification garde un format valide, c'est le HMAC qui l'arrête."])
e.ouverture("Sûr, mais incalculable",
            "Le chiffrement authentifié rejette un chiffré modifié.\n"
            "Impossible, donc, de calculer sur ces données sans les déchiffrer.\n"
            "Le chiffrement homomorphe permet justement ce calcul.", [
    "C'est une excellente propriété de sécurité. Mais elle interdit tout calcul sur le chiffré : "
    "le serveur devrait d'abord déchiffrer les données.",
    "C'est ce verrou que lève le chiffrement homomorphe. À partir de l'exercice 4, on construit ses briques "
    "mathématiques."])

if __name__ == "__main__":
    e.principal()
