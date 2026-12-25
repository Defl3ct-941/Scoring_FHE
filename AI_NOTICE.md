# Notice d'utilisation de l'intelligence artificielle

Projet FYC ESGI 2026-2027 « Scoring financier sur données chiffrées via FHE ».
Auteurs : Ravin THILAGARASA et Thomas GRUNDSZTEJN.

Cette notice accompagne l'ensemble des livrables (dépôt, cours Moodle, cas
pratiques, poster, vidéos). Elle indique, partie par partie, ce qui a été
produit ou modifié avec l'aide d'une IA générative et dans quel but. L'usage de
l'IA, y compris le retrait de ses marqueurs dans les fichiers, a été autorisé
par l'ESGI et par M. Trancho, à la condition que cette notice existe et reste
jointe aux livrables.

## Outil utilisé

- Assistant de programmation et de rédaction : Claude (Anthropic), via
  Claude Code, de novembre à décembre 2026.
- Synthèse vocale : VoxCPM2, exécuté en local, à partir d'un échantillon de la
  voix de Thomas GRUNDSZTEJN et, pour une partie des vidéos, de Ravin
  THILAGARASA, avec leur accord (voir « Vidéos »).

## Rôle des auteurs

Les auteurs ont choisi le sujet, fixé le plan du cours, les exigences de chaque
livrable et les corrections à apporter. Ils ont relu, demandé des corrections
et validé chaque contenu avant publication. Ravin THILAGARASA a relu le cours
Moodle et le poster (corrections C01 à C21 et B1 à B6, novembre 2026) ; ces
corrections ont ensuite été appliquées avec l'aide de l'IA.

Légende : **Généré** = premier jet produit par l'IA, relu et corrigé par les
auteurs. **Assisté** = travail des auteurs repris, complété ou corrigé avec
l'IA. **Sans IA** = pas d'usage de l'IA connu.

## Détail par partie

### Cours Moodle (fyc.esgi.fr, cours 1010)

| Élément | Usage | Pour quoi |
| --- | --- | --- |
| Structure en 7 parties, page « Commencer ici », premier Livre FHE (4 chapitres), devoir TP, sondage, glossaire initial (~50 entrées) | À préciser par les auteurs | Contenu en place avant le 8/11/2026 |
| Livre de cours : sous-chapitres Paillier pas à pas, FHE, LWE et bruit, BGV/BFV, TFHE, bootstrapping, panorama, CKKS détaillé | Généré | Rédaction du texte du cours |
| Leçon « scoring » (6 pages, 6 questions), Livres « État de l'art » et « Limites », page Perspectives, page de contexte, résumés des 9 sections | Généré | Rédaction du texte du cours |
| Glossaire : ~22 entrées ajoutées, corrections | Généré / Assisté | Définitions |
| Examen final (40 QCM) et autoévaluation | Généré | Rédaction des questions, puis rééquilibrage des réponses (longueur, mélange) |
| Page Atelier fhe-cli, dossier des exécutables, page Poster | Généré | Mise à jour pour les nouvelles versions |
| TP en trois parties (barème 6/5/7/2) et archive prototype | Assisté | Mise en conformité avec la consigne ESGI (trois parties) |
| Application des corrections de Ravin, tags des activités et questions | Assisté | Correction et organisation |

L'IA a saisi ces contenus dans Moodle par le navigateur, la session étant
ouverte par l'auteur lui-même (aucun identifiant transmis à l'IA).

### Cas pratiques : fhe-cli et atelier web (`03_cas_pratiques/`)

| Élément | Usage | Pour quoi |
| --- | --- | --- |
| Atelier web (10 exercices) et première version CLI (3 exercices) | À préciser par les auteurs | Contenu en place avant le 8/11/2026 |
| Outil `fhe-cli` 1.1.0 à 1.5.1 : paquet PyPI, commandes (`start`, `check`, `next`, `previous`, `help`), alias, solutions verrouillées, vérifications encodées | Généré | Développement de l'outil façon rustlings |
| Exercices 4 à 10 dans la CLI, énoncés en français, corrections des énoncés (1.5.1) | Généré / Assisté | Portage depuis l'atelier web et formulations exactes |
| Exécutables PyInstaller par OS, CI GitHub Actions (`fhecli.yml`), publication PyPI | Généré | Distribution |
| `Fiche_Atelier_CLI.docx` (version 1.5.0) | Généré | Fiche élève |

### Démonstrateur (`04_demo/`)

| Élément | Usage | Pour quoi |
| --- | --- | --- |
| Application web initiale (AES, Paillier, CKKS) | À préciser par les auteurs | Contenu en place avant le 8/11/2026 |
| Mise à jour des dépendances, images Docker Python 3.14 | Assisté | Maintenance |
| Client séparé (`client/client.py`), API `/api/v2`, `protocol.py`, 36 tests, `benchmark_v2.py` (travail de Ravin, PR 12) | Assisté | Séparer client et serveur, mesures reproductibles |
| Clé Paillier à la taille exacte, CI `demo.yml` | Généré | Correction et tests automatiques |

### Poster scientifique (`05_poster/`)

| Élément | Usage | Pour quoi |
| --- | --- | --- |
| Mise en page A0 (`poster.html`), textes des blocs, scripts `build_poster.py` et `benchmark.py` | Généré | Création du poster |
| Mesures affichées (`data/mesures*.json`) | Assisté | Chiffres issus de l'exécution réelle du prototype, pas inventés |
| Corrections de formulation et de chiffres (v2, polynôme de sigmoïde) | Assisté | Cohérence avec le cours |

### Vidéos (`06_video/`)

| Élément | Usage | Pour quoi |
| --- | --- | --- |
| Vidéos Introduction, Rappels, FHE, PRESENTATION FYC, gabarits PowerPoint, `SCRIPT_VIDEO_CAS_PRATIQUE.md` | À préciser par les auteurs | Contenu en place avant le 8/11/2026 |
| `CONDUCTEURS_CAPSULES.md` (trames des 8 capsules) | Généré | Plans des vidéos à enregistrer par les auteurs |
| Corrections du script du cas pratique et des gabarits | Assisté | Chiffres v2, formulations |
| Vidéos de live coding des exercices 1 à 10 de fhe-cli (`live_coding_exN_*.mp4`, sous-titres, textes de voix off) et leur générateur (`live_coding/`) | Généré | Animations expliquant chaque correction pas à pas ; les sorties de terminal viennent du vrai fhe-cli 1.5.1. Non publiées à la date de cette notice |
| Versions avec voix off des exercices 1 à 10 (`live_coding_exN_*_voix.mp4`) | Généré | Texte écrit par l'IA, lu par un clone de la voix de Thomas GRUNDSZTEJN (VoxCPM2, en local, à partir de son propre enregistrement et à sa demande) |
| Seconde version des exercices 2, 4, 6, 8 et 10 (`live_coding_exN_*_voix_ravin.mp4`) | Généré | Même procédé, avec un clone de la voix de Ravin THILAGARASA (VoxCPM2, en local, à partir de son enregistrement et avec son accord) |

### Dépôt et documents annexes

| Élément | Usage | Pour quoi |
| --- | --- | --- |
| Recherche (`01_recherche/`), plan, bibliographie, glossaire (`02_cours/`) | À préciser par les auteurs | Contenu en place avant le 8/11/2026 |
| Réorganisation du dépôt par livrable, README, CHANGELOG, `.gitignore`, traduction de la carte mentale | Assisté | Organisation et documentation |
| Messages de commit, descriptions de PR, historique git | Assisté | Rédaction ; historique réécrit le 14/11/2026 pour retirer les mentions de l'outil |

### Résumé personnel

Un brouillon a été généré le 10/11/2026 pour servir de base de travail ; il
n'a pas été conservé (PR fermée sans fusion). Le résumé remis est rédigé par
chaque auteur.

## Ce que l'IA n'a pas fait

- Les mesures de performance proviennent de l'exécution du code, pas de l'IA.
- Les enregistrements de voix et de visage des auteurs ne sont pas générés,
  sauf les voix off clonées (Thomas GRUNDSZTEJN et Ravin THILAGARASA) des
  vidéos de live coding (voir « Vidéos »). Aucune mention n'apparaît dans ces
  vidéos : cette notice est le seul endroit où ces clonages sont déclarés.
- Les choix pédagogiques finaux et la validation des contenus reviennent aux
  auteurs.

## Retrait des marqueurs d'IA

Avec l'accord de l'ESGI, les mentions de l'outil (lignes de co-auteur dans les
commits, signatures dans les PR) et les marqueurs techniques éventuels
(caractères invisibles, métadonnées) peuvent être retirés des fichiers et du
Moodle. Ce retrait ne change pas le contenu décrit ici : cette notice en tient
lieu et doit rester jointe aux livrables.
