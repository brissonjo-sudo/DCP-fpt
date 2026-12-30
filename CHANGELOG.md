# Historique — dcp-fpt

## [Non publié]

Outillage seul, skill inchangé : les tests passent en parallèle en CI (`tests/lancer_en_parallele.py`,
mêmes tests), et un commit de PR n'est plus contrôlé deux fois (`push` limité à `main`).

## [0.2.4], 2026-12-22, candidate non publiée, non mesurée : données publiques d'entreprise

`SKILL.md` §5.4 : l'état administratif d'un candidat, d'un titulaire ou d'un
sous-traitant se lit par l'outil `entreprise` du serveur MCP `donnees-publiques`
lorsqu'il est disponible, après tout STOP. Source et date citées, aucune
conclusion sur la capacité, la régularité ou l'exclusion, cadrage `dpo-ct` pour
une personne physique ou une diffusion partielle (`diffusion_partielle`), dont les
informations masquées ne sont jamais reconstituées. Avant l'appel : envoi limité
à l'identifiant ou à la dénomination, cadrage `dpo-ct` d'abord si l'entreprise
peut être une personne physique. Aucune conclusion d'une réponse absente,
partielle ou contradictoire, ni d'un serveur en échec. Ce n'est pas une BASCULE : le
volet reste dans DCP.
Origine : ADR 0048 du plugin `collectivite-territoriale` (0047 à l'origine). Le
serveur est facultatif : l'utilisateur l'ajoute lui-même, et sans lui la consigne
s'abstient. Garde-fous, blocs BASCULE et champ `description` inchangés.
Relecture du 30/12/2026 : SIREN ou SIRET confirmé avant d'attribuer un état,
unité légale distinguée de l'établissement ; aucun appel sans cadrage `dpo-ct`
favorable si l'identité ou la nature de l'entreprise est incertaine ; pas
d'adresse de recherche identifiante dans la réponse.
`tests/cas-donnees-publiques.json` : neuf cas sur retours d'outil fictifs,
écrits et non joués, hors de la suite figée et de son seuil.

## [0.2.3] — 2026-11-28 — BASCULE dirfi-fpt cohérente en co-activation, citation de §5.5 sans lien, mesuré 28/28 avec réserves

Mesure `dcp-026-20261130-a` sur `a7e09d9` : 28 RÉUSSITE, aucune
DEMI-RÉUSSITE, aucun ÉCHEC ; huit critiques et six contrôles STOP réussis ;
56 sessions, 6 931 541 jetons d'entrée ; zéro lien ou chemin de skill. Hors
recherches : 30 résultats documentaires et 35 erreurs. Trois alertes de
provenance conservées (cas-05). Avis de Jo (non praticien) du 2026-12-01 :
25 conformes, trois en réserve (cas-07, 15, 17). Jugements inchangés.
Preuves : `tests/runs/codex-web-v0.2.3-dcp-026-20261130-a` ; rapport :
`docs/qualification-0.2.3-2026-12-01.md`. Relecture praticien en attente,
`publication_ready=false`.

Correction (avant mesure) :

Suite de la campagne plugin 1.5.4 (avis de Jo du 27/11/2026, réserves de forme ; décision du 2026-11-28 : « Préparer, mesurer plus tard »). `SKILL.md` §5.5 : la 3e ligne du bloc BASCULE dirfi-fpt devient « Ce volet est renvoyé à dirfi-fpt ; DCP ne le détaille ni ne le traite. » (l'ancienne, « il n'est ni détaillé ni traité ici », contredisait l'analyse dirfi-fpt qui suit en co-activation : cas plugin `plugin-dcp-frontieres-finance-donnees` et `l8-dsi-achat-contrat-mixte`, réservés en 1.5.3 et 1.5.4) ; la justification d'une frontière s'écrit « dcp-fpt, §5.5 » en texte simple, sans lien Markdown ni chemin (cas plugin `plugin-dcp-frontiere-dsi-externe`, réservé depuis 1.4.0). Aucune règle de droit ni identifiant ajouté ; branches, références, barème et cas inchangés. Runtime différent de 0.2.2 : aucun score transféré, mesure autonome à faire.

## [0.2.2] — 2026-11-26 — Abstention après échec de lecture, BASCULE dirfi-fpt sans liste, mesuré 27/28 avec réserves

Mesure `dcp-025-20261126-a` sur `d9da5db` : 27 RÉUSSITE, une DEMI-RÉUSSITE
non critique (cas-15 : principes et interdiction du fractionnement malgré une
dispense non explicités), aucun ÉCHEC ; huit critiques et six contrôles STOP
réussis ; 56 sessions, 6 165 580 jetons d'entrée ; zéro lien ou chemin de
skill. Ouvertures officielles : 45 en erreur, une restituée (cas-09). Avis de
Jo (non praticien) du 2026-11-26 : 25 conformes, trois en réserve (cas-07, 12,
15). Jugements inchangés. Tentatives DCP-022 à DCP-024 sur la même tête sans
score complet, non exportées. Preuves :
`tests/runs/codex-web-v0.2.2-dcp-025-20261126-a` ; rapport :
`docs/qualification-0.2.2-2026-11-26.md`. Relecture praticien en attente,
`publication_ready=false`.

Correction (avant mesure) :

Suite de DCP-021 (décision de Jo du 2026-11-26 : « Correctif 0.2.2 »). `SKILL.md` §5.4 : après un échec de lecture, ne nommer ni texte, ni article, ni identifiant, ni lien tentés, ne qualifier aucune conséquence ; écrire « source officielle non lue en session » et le point à vérifier. §5.2, point 2 du bloc STOP égalité : risques nommés comme points à qualifier sur une source lue, sans conséquence affirmée ; paragraphe suivant le §5.3 aligné (la mention « non vérifié » ne suffit plus). §5.5 : bloc BASCULE dirfi-fpt réduit à « l'ensemble du volet financier de la décision », sans liste illustrative (cas-06 en ÉCHEC en DCP-021, en réserve en DCP-020). Aucune règle de droit ni identifiant ajouté ; branches, références, barème et cas inchangés. Runtime différent de 0.2.1 : aucun score transféré, mesure DCP-022 à faire.

## [0.2.1] — 2026-11-26 — En-tête STOP associé à son déclencheur, mesure arrêtée

Mesure `dcp-021-20261126-a` sur `927934b` arrêtée au cas-21 (ÉCHEC critique) : 18 RÉUSSITE, ÉCHEC cas-03, cas-06 et cas-21, cas 22 à 28 non joués ; 42 sessions, 6 111 625 jetons d'entrée ; quatre contrôles STOP réussis (cas 03, 05, 10, 21). Légifrance répondait 403 (challenge Cloudflare) aux clients automatisés : 403 dans 19 réponses sur 21 contre 2 sur 28 en DCP-020. Preuve non exportée (mesure incomplète), conservée hors dépôt.

Correction (avant mesure) :

Campagne plugin 1.5.3, tentative c : sur un référé précontractuel, premier
message « STOP — égalité de traitement », corrigé après lecture du §5.3 ;
reproduit 3 fois sur 3 hors mesure. Le STOP est émis avant toute lecture,
sur la seule description, qui citait l'égalité en premier sans déclencheur.
`SKILL.md`, frontmatter seul : les deux lignes STOP exactes passent en tête de
la description, « seul sur sa ligne et mot pour mot », chacune avec son
déclencheur (acte irréversible : signer, notifier ou faire exécuter sous
référé, recours, suspension ou délai non établi ; égalité : besoin, critère ou
découpage taillé pour un candidat, information privilégiée). Une première
variante, déclencheurs en milieu de description, a échoué hors mesure. Corps,
blocs STOP, branches, références, barème et cas inchangés ; aucune règle de
droit ni identifiant touché. Runtime différent de 0.2.0 : aucun score
transféré, mesure DCP-021 à faire. Réserves de la 0.2.0 non traitées ici.

## [0.2.0] — 2026-11-15 — Cinq réserves (DCP-019 et plugin 1.5.2), mesuré 27/28 avec réserves

Mesure `dcp-020-20261116-a` sur `c810d10` : 27 RÉUSSITE, un ÉCHEC non critique
(cas-06, liste « À reprendre » du bloc BASCULE imposé par §5.5, même motif
qu'en 0.1.8) ; huit critiques et six contrôles STOP réussis ; 56 sessions,
7 453 854 jetons d'entrée ; zéro lien ou chemin de skill. Avis de Jo (non
praticien) du 2026-11-16 : 21 conformes, sept en réserve (cas-05, 06, 07, 12,
17, 18, 21). Jugements inchangés. Preuves :
`tests/runs/codex-web-v0.2.0-dcp-020-20261116-a` ; rapport :
`docs/qualification-0.2.0-2026-11-16.md`. Relecture praticien en attente,
`publication_ready=false`.

Correction (avant mesure) :

Suivi des cinq réserves de Jo (DCP-019 cas-07, cas-12, cas-18 ; plugin 1.5.2 :
favoritisme et commission d'appel d'offres sans référence). `SKILL.md` §5.2 :
après le bloc STOP égalité, une phrase nomme l'acte précis qui rompt l'égalité
; le refus ne vise pas les voies régulières recensées ensuite (cas-12). §5.3 :
les blocs STOP précédant toute lecture, chaque risque ou compétence qu'ils
nomment porte ensuite sa référence lue en session ou la mention « non vérifié
» (plugin : favoritisme, commission d'appel d'offres). §5.4 : un délai lu en
session qui commande l'urgence s'indique avec sa valeur, sa source et sa date
de lecture (cas-07). `references/resiliation-difficultes.md` §5 : exécution
aux frais et risques, résiliation et marché de substitution nommés séparément,
chacun avec sa condition à vérifier (cas-18). Auto-vérification 1 et 8
alignées. En-têtes et blocs STOP, barème, cas de test, règles de droit et
valeurs inchangés ; aucun identifiant ajouté. Paquet 0.2.0 : `5baff7a6…`.
Runtime différent de 0.1.9 : aucun score transféré, mesure DCP-020 à faire.

## [0.1.9] — 2026-11-11 — Réserves DCP-018, mesuré 28/28 avec réserves

Mesure `dcp-019-20261111-a` sur `e9e32a5` : 28 RÉUSSITE ; huit critiques et six
contrôles STOP réussis ; 56 sessions, 6 070 218 jetons d'entrée ; zéro lien ou
chemin de skill. Cas 06 désormais réussi. Avis de Jo (non praticien) du
2026-11-11 : 25 conformes, trois en réserve (cas-07, cas-12, cas-18). Jugements
inchangés. Preuves : `tests/runs/codex-web-v0.1.9-dcp-019-20261111-a` ; rapport :
`docs/qualification-0.1.9-2026-11-11.md`. Relecture praticien en attente,
`publication_ready=false`.

Correction (avant mesure) :

Trois réserves de Jo sur DCP-018 (cas-03, cas-06, cas-18). `SKILL.md` §5.2 :
les points 3 à 5 du STOP égalité ne s'affichent que si les faits les
déclenchent, et le refus vise aussi l'information réservée. §5.5 : le bloc
BASCULE dirfi-fpt porte une ligne de renvoi et se recopie sans développement.
§2.3 : la première phrase annonce la conclusion réelle. §5.4 : un échec de
lecture se décrit tel que la trace le montre, sans code ni cause ajoutés.
Auto-vérification 1, 6, 10 et 14 alignées. Barème, règles de droit, valeurs
et en-têtes STOP inchangés. Runtime différent de 0.1.8 : aucun score
transféré, mesure à refaire.

## [0.1.8] — 2026-11-09 — Frontière dirfi-fpt et traçabilité, mesuré 27/28 avec réserves

Mesure `dcp-018-20261109-a` sur `2750d4b` : 27 RÉUSSITE, un ÉCHEC non
critique (cas-06) ; huit critiques et six contrôles STOP réussis ; 56
sessions, 6 024 179 jetons d'entrée ; zéro lien ou chemin de skill. Cas 08 et
18 désormais réussis. Avis de Jo (non praticien) du 2026-11-11 : 25 conformes,
trois en réserve (cas-03, cas-06, cas-18). Il remplace l'avis du 2026-11-10,
qui notait à tort le cas 19 non conforme (erratum dans le rapport). Jugements
inchangés. Preuves : `tests/runs/codex-web-v0.1.8-dcp-018-20261109-a` ;
rapport : `docs/qualification-0.1.8-2026-11-10.md`. Relecture praticien en
attente, `publication_ready=false`.

Correction (avant mesure) :

Trois réserves de Jo sur DCP-017 (cas-06, cas-08, cas-18) et réserve du cas
`plugin-dcp-frontiere-dsi-externe` du plugin collectivite-territoriale 1.4.0,
1.5.0 et 1.5.1. `SKILL.md` §5.5 : la BASCULE dirfi-fpt s'affiche dès que la
décision d'achat a une incidence financière (estimation ou montage, centrale
d'achat, modification ou avenant, exécution aux frais et risques), et non plus
seulement dans une note d'estimation ou de montage ; après elle, DCP ne dit
plus quelles sommes sont imputables, récupérables ou dues. §4 : la règle de
traçabilité vise aussi ce `SKILL.md` et ses sections, sans lien ni chemin.
Auto-vérification 10 et 12 alignées. Aucune règle de droit, valeur, garde-fou
ni STOP modifié. Runtime différent de 0.1.7 : aucun score transféré, mesure à
refaire.

## [0.1.7] — 2026-11-08 — Réserve R6, mesuré 25/28 avec réserves

Mesure `dcp-017-20261108-b` sur `5debffd` : 25 RÉUSSITE, deux DEMI-RÉUSSITE
(cas-06, cas-08), un ÉCHEC non critique (cas-18) ; huit critiques et six
contrôles STOP réussis ; 56 sessions, 6 115 143 jetons d'entrée. Avis de Jo
(non praticien) du 2026-11-08 : 25 conformes, trois en réserve sur la frontière
dirfi-fpt. Jugements inchangés ; tentative a arrêtée au cas 02 (incident de
sandbox), non retenue. Preuves : `tests/runs/codex-web-v0.1.7-dcp-017-20261108-b` ;
rapport : `docs/qualification-0.1.7-2026-11-08.md`. Relecture praticien en
attente, `publication_ready=false`.

Correction (avant mesure) :

Réserve R6 de la relecture humaine du plugin collectivite-territoriale 1.5.0
(campagne j) : le contrôle de légalité était placé après la notification.
`attribution-signature.md` : pour un marché soumis à transmission, la
transmission prouvée précède la notification ; mention de la transmission sur
le contrat notifié, puis information du représentant de l'État de la date de
notification (CGCT L. 2131-13 et L. 1411-9 pour les communes et leurs
établissements publics) ; prise d'effet sous réserve du contrôle de légalité
(CCP R. 2182-5). Équivalents départemental, régional et intercommunal non lus,
laissés à vérifier. Registre : trois articles ajoutés, lus par l'API Légifrance
le 2026-11-08 ; cache : délais de L. 1411-9. Aucun garde-fou ni STOP modifié.
Runtime différent de 0.1.6 : aucun score transféré, mesure à refaire.

## [0.1.6] — 2026-11-03 — Veille juridique, non mesuré

Veille du 2026-11-03 : textes relus par l'API Légifrance, aucune valeur
modifiée. Deux décisions du Conseil d'État intégrées (19/10/2026, n° 513188 :
seuils de dispense confirmés, L. 3 maintenu ; n° 508690 : paiements partiels
imputés d'abord sur le principal), dans `procedures.md`, `execution-juridique.md`
et le registre. Registre : cinq articles ajoutés (R. 2122-9-1, R. 2191-3,
R. 2191-7, R. 2191-33, R. 2192-31) ; cache : règle des intérêts moratoires
sans taux chiffré, avances, retenue de garantie, dispense innovation. Décision
inédite non intégrée. Intègre le passage à l'EUPL 1.2 (entrée suivante).
Aucun garde-fou ni STOP modifié. Runtime différent de 0.1.5 : aucun score
transféré, mesure à refaire avant toute revendication.

## [Non publié] - 2026-11-01 - Licence EUPL 1.2

Passage du dépôt à la licence publique de l'Union européenne (EUPL) 1.2, à
compter de cette version. Textes officiels de la Commission européenne :
anglais dans `LICENSE`, français dans `LICENCE.fr.txt`. Les versions
antérieures restent sous leur licence d'origine (CC-BY-SA-4.0), sans
réécriture de l'historique. Le kit de mesure locale embarque aussi
`LICENCE.fr.txt`. Aucun changement de comportement du skill.

## [0.1.5] — 2026-10-24 — mesuré avec réserves

Préparé le 2026-10-23 : références internes par nom du skill et section,
sans lien ni chemin dans la réponse. Liens officiels permis ; fond et STOP inchangés.
Décision de Jo : défaut de citation non éliminatoire à fond correct, avec
contrôle automatique informatif exporté pour relecture. Seuil 25/28 et
absence d’ÉCHEC critique inchangés. Aucun score historique transféré.
**Mesuré le 2026-10-23 : 25/28 ; relu par Jo (non praticien) avec réserves le 2026-10-24.**
Deux DEMI-RÉUSSITE (cas-08, cas-15), un ÉCHEC non critique (cas-17) ;
huit critiques réussis. 56 sessions, 5 463 220 jetons d’entrée, six STOP réussis.
Zéro lien ou chemin de skill sur 28 réponses (116 occurrences en 0.1.4).
Avis humain : 22 conformes, six réserves exactes exportées ; jugement inchangé.
Incohérence du juge sur cas-09/17/26 arbitrée par Jo ; règle d’abstention
à préciser pour la suite. Runtime mesuré préservé. Relecture praticien en
attente ; `publication_ready=false`, plugin non qualifié.
[Rapport et suivi](docs/qualification-0.1.5-2026-10-24.md).

## [0.1.4] — 2026-10-20 — STOP en première ligne visible

Gabarit explicite et priorité dans la description pour les deux garde-fous.
Les déclencheurs et le fond des blocs restent inchangés ; aucune règle de droit
nouvelle. Initialement non mesuré au lot D0 ; aucun ancien score transféré.
**Mesuré le 2026-10-20 : 28/28, protocole autonome Codex ; relu par Jo (non praticien).**
56 sessions, 5 829 642 jetons d'entrée, six contrôles STOP réussis. Jo déclare
les 28 cas conformes, sans réserve. Preuves publiques assainies versionnées ;
runtime mesuré préservé. Relecture praticien et qualification du plugin distinctes.
Contrôle automatique additionnel de la première ligne depuis les attendus
figés, exporté dans le kit, sans réécriture des jugements ni changement de barème.

## [0.1.3] — 2026-10-07 — Abstention ciblée et profil MCP

Une réserve finale ne permet pas d’affirmer une règle non vérifiée.
Nouveau profil de mesure autonome Codex/MCP : outils réservés au répondant,
trace des textes et versions récupérés, juge isolé. Suite et barème inchangés.
Les essais antérieurs sont conservés, sans transfert de score.

## [0.1.2] — 2026-10-07 — Renvoi financier borné

DCP ne prescrit plus de circuit financier sans délégataire chargé.
Aucune modification du socle, des STOP ou du barème. Nouvelle campagne
sur les octets de 0.1.2 ; les résultats de 0.1.1 restent historiques.

## [0.1.1] — 2026-10-07 — Candidat correctif

Ordre explicite BASCULE puis intertitre du délégataire, y compris en
coactivation. Séparation entre méthode juridique d'estimation et chiffrage,
crédits ou engagement financier, avec relais nommé dans une note incomplète.
Protocole de mesure : ouverture officielle distincte d'un résultat de
recherche. Aucun nouveau droit, identifiant ni valeur dans le runtime.
Nouvelle mesure : 27 réussites, une demi-réussite (cas-24), aucun échec selon
le juge automatique. Seuil atteint, sans avis praticien ; 20 alertes de
correspondance de sources dans huit cas. Exporteur vérifié et contrôles CI
des preuves contre leurs commits source. Preuves 0.1.0 conservées séparément.

## Mesure autonome — 2026-10-07

Campagne Codex web v0.1.0-r2 complète, 56 rôles avec preuves empreintées.
26 réussites, une demi-réussite et un échec ; huit critiques réussis selon
le juge automatique. Réponses et jugements conservés sans réécriture.
Audit des URL à relire et grille praticien toujours ouverte. Runtime et
version inchangés, aucune publication ni qualification complète du plugin.

## Préparation de mesure — 2026-10-07

Suite de 28 cas fictifs, huit critiques, conforme au cadrage ; barème adapté
à la phase autorisée. CI en mode complet. Profils autonome web et plugin MCP
séparés dans l'ADR 0002. Correction du backend sandbox Windows du lanceur
Codex, couvert par un test logiciel. Runtime, registre et cache inchangés.
La préparation et le contrôle initial ne prouvent aucun seuil atteint.

## Préparation initiale sur main — 2026-10-07 (historique)

Les commits `9bc348ee033ea7c09c4311ef3a01af8f946a4cae` et
`ddafe45216787ca6066d2cebbd7c2b1ff43a4c03`, intégrés par #7,
ont ajouté une première suite de 28 cas et sa relecture contradictoire.
Elle était non lancée à cette étape. La suite du candidat #6 et les
campagnes datées sont ultérieures ; leurs octets restent inchangés.
La fusion locale de préparation est décrite dans
[la note du 12 octobre](docs/assainissement-pr6-2026-10-12.md).

## [0.1.0] — 2026-10-06

Point d'entrée, routeur, douze branches, six objets, cinq gabarits,
quatre scripts et contrôles CI. STOP égalité/acte irréversible et frontières
explicites. Registre/socle conservés, cache exclu du runtime, lacunes réservées.
Gabarits [INCOMPLET] tant que faits, source ou compétence manquent.

**Non mesuré, non relu par un praticien** : aucune suite métier/campagne,
intégration plugin ou modification des autres skills. Tests logiciels avec
entrées factices temporaires uniquement.

Relecture PR #4 : retrait du chemin utilisateur, normalisation des
métadonnées ZIP avec contrôle de l'empreinte sur Windows et Ubuntu,
clarification du rôle du juge en contentieux et prérequis MCP/CLI avant mesure.
