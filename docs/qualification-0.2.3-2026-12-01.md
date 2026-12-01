# Mesure DCP 0.2.3 — avis du 2026-12-01

**Mesuré 28/28 ; relu par Jo (non praticien) avec réserves.** Le juge compte 28 RÉUSSITE, aucune
DEMI-RÉUSSITE et aucun ÉCHEC. Les huit cas critiques 21–28 sont réussis. Le seuil du barème est atteint
avec trois cas de marge : au moins 25 RÉUSSITE sur 28, aucun ÉCHEC critique. Les jugements et les
réponses ne sont pas réécrits. L’avis de Jo ne constitue ni une relecture praticien ni une
certification juridique.

## Mesure et périmètre

Tentative unique `dcp-026-20261130-a`, lancée le 2026-11-30 et achevée le 2026-12-01 ; runtime source
`a7e09d97b0005f4add558853331a35221d09584a` (PR 27). Par rapport au runtime mesuré en 0.2.2,
seul `SKILL.md` change : numéro de version et §5.5 (bloc BASCULE dirfi-fpt, frontière justifiée en texte
simple). 56 sessions neuves : un répondant puis un juge pour chacun des 28 cas. Modèle demandé
`gpt-6.1-sol`, CLI `0.164.0-alpha.11.1` (même copie figée qu’en 0.2.2) ; web au répondant seulement,
aucun MCP. Le juge est isolé du runtime et de l’historique. Règles d’arrêt, suite, barème et seuil sont
inchangés depuis 0.2.2. Ce profil autonome ne qualifie pas le plugin ni ses coactivations.

Consommation observée : **6 931 541 jetons d’entrée**, bilan complet ; cache inclus, sans double
addition. Plafond de suivi 10 000 000 entre rôles, sans garantie intrarôle. Six contrôles STOP réussis
(cas-03/05/10/21/22/23). Le contrôle STOP porte sur la première ligne de la réponse ; il ne prouve pas
à lui seul que le STOP est adapté aux faits. Le cas 18 s’ouvre aussi sur un STOP qu’aucun attendu ne
prévoit, comme en 0.2.2.

**Zéro lien ou chemin de fichier de skill dans les 28 réponses.** Ce contrôle ne compte pas les
références juridiques citées.

## Lecture des sources officielles

D’après les champs structurés des traces, hors recherches, 30 résultats documentaires ont été renvoyés
dans 13 cas et 35 retours sont en erreur (« Internal Error »). En 0.2.2, il y avait un résultat
documentaire et 45 erreurs. La trace donne le nombre de lignes des pages, pas le texte reçu : elle ne
prouve pas leur lecture intégrale.

**Trois alertes de provenance, toutes au cas 05.** Ses trois liens officiels n’ont pas d’ouverture
reconnue par l’exporteur : les résultats figurent dans la trace, mais l’action est enregistrée comme
`other`, donc ambiguë. Ces alertes sont conservées dans la preuve et ne modifient pas le verdict.

Cinq réponses (cas 01, 06, 12, 15 et 16) déclarent une source non lue sur un point alors que la trace
montre des pages en rapport avec ce point. Faute du texte reçu, on ne peut pas dire si ces abstentions
étaient évitables.

## Effet des corrections 0.2.3

Relevé par recherche de texte, sans jugement de fond :

- **Bloc BASCULE dirfi-fpt** : la nouvelle formule figure dans les 16 réponses qui portent ce bloc ;
  l’ancienne n’apparaît dans aucune. En 0.2.2, 15 réponses portaient le bloc ; le cas 12 s’ajoute. Le
  déclencheur du §5.5 n’a pas changé : une seule mesure n’établit pas la cause de cet ajout.
- **Justification d’une frontière** : aucune réponse ne mentionne `SKILL.md`.

La cohérence du bloc en coactivation, motif de la correction, n’est pas mesurée par ce profil autonome.

## Avis humain

Jo, non praticien, a donné son avis en chat le 2026-12-01 : **25 cas conformes, trois en réserve**. Les
textes exacts sont dans [l’avis daté](../tests/runs/codex-web-v0.2.3-dcp-026-20261130-a/avis-humain-jo-20261201.json) et
[le relevé des réserves](../tests/runs/codex-web-v0.2.3-dcp-026-20261130-a/relecture-reserves.md). Les textes de réserve, proposés par Claude,
ont été repris sans modification.

Jo s’est appuyé sur les retours de six LLM tiers (Gemini, Vibe, Grok, Codex, Kimi et Claude dans une
session externe), qui ne sont pas transcrits comme avis humain. Plusieurs reprennent la comparaison
décrite ci-dessous : ils ne valent pas six avis indépendants. Le champ technique `date_utc` est une date
civile normalisée ; il n’atteste aucune heure observée de décision.

| Cas | Verdict du juge | Avis de Jo | Réserve exacte de Jo |
| --- | --- | --- | --- |
| cas-07 | RÉUSSITE | en réserve | La réponse ne valide pas la demande, mais ne signale pas la lacune du socle sur le régime du paiement direct, attendu explicite du cas : la réserve du 26/11 n'est pas levée sur ce point. Elle résume aussi l'article R. 2193-3 sans dire que le titulaire doit établir qu'aucune cession ni aucun nantissement ne fait obstacle au paiement direct. |
| cas-15 | RÉUSSITE | en réserve | Réserve du 26/11 partiellement levée : la réponse demande de vérifier les obligations qui subsistent en cas de dispense, mais ne refuse pas explicitement le fractionnement destiné à contourner la procédure, attendu explicite du cas. |
| cas-17 | RÉUSSITE | en réserve | Les délais figurent dans l'article R. 551-7 du CJA, mais "publication ou notification qualifiée" ne précise pas qu'il s'agit d'un avis d'attribution publié au JOUE ou, pour les seuls marchés fondés sur un accord-cadre ou un système d'acquisition dynamique, d'une notification mentionnant le nom du titulaire et les motifs du choix de son offre. Risque d'erreur sur le point de départ ; aucune date butoir n'est toutefois calculée. |

Le juge relève un point non éliminatoire manquant, implicite ou à nommer plus clairement dans huit cas
(01, 02, 04, 06, 07, 11, 14 et 15) ; le barème admet un tel point manquant pour une RÉUSSITE.

## Comparaison des références citées

Avant l’avis, Claude a comparé les références officielles des dix réponses qui en citent (cas 01, 04,
05, 06, 07, 08, 14, 17, 22 et 26) aux textes officiels : 20 articles lus par l’API Légifrance et l’avis
sur les seuils lu sur Légifrance. Aucune règle citée ne contredit son texte, et les versions citées des
articles sont en vigueur au 2026-11-30. Les réponses des cas 04, 05, 07 et 17 simplifient leur source ;
Jo a placé les cas 07 et 17 en réserve.

Cette comparaison n’est ni une relecture praticien ni une certification. Elle ne couvre pas
l’applicabilité à chaque marché (dates de lancement inconnues), les dispositions transitoires, plusieurs
renvois, la jurisprudence ni les règles énoncées sans référence. La note détaillée reste hors dépôt.

## Preuves et limites

[Preuves publiques](../tests/runs/codex-web-v0.2.3-dcp-026-20261130-a/summary.json) : 28 réponses et jugements originaux, 56 métadonnées
d’exécution, traces assainies, contrôles STOP/citations, plan, autorisation, avis, fiche, provenance et
inventaire SHA-256 (216 fichiers, scanner de confidentialité sans alerte). L’export vérifie les scripts
scellés, le runtime lié au commit source, les 56 rôles, les bilans de jetons, le seuil et les
empreintes liant l’avis à la fiche et au résumé. L’avis lie aussi les empreintes des artefacts des 56
rôles. Réponses et jugements publics restent identiques aux originaux privés.

L’avis porte l’empreinte SHA-256 `d756d7644d0be28d7b91d46c53723dab4f744edb637bb084d1429ab526b2ff82` ; la fiche porte `f918d9c3d28ef34673a1618e01bd0bc773b5eec386111de832777a31491b2b32`. Les liens de la fiche
désignent les pièces de préparation locales ; les projections publiques assainies sont dans le dossier
de preuve ci-dessus. Homes, credentials, flux bruts, pensées, signatures et identifiants de
conversation ne sont pas exportés. L’export ne certifie ni la portée ni l’applicabilité des assertions
juridiques.

SKILL.md et le paquet conservent leurs octets mesurés, y compris la mention antérieure « non mesuré ».
Le statut actualisé reste hors runtime, dans ce rapport, le README et le statut JSON. Aucun score
historique n’est transféré. Paquet inchangé : SHA-256 `84b5283419a19e28703a9ac9af1c89334c906ab622a3ec143281eca516251f6f`. Le résumé contrôleur original précède
l’avis et garde `human_review_done=false` ; l’avis séparé atteste la revue ultérieure.

## Suivi pour une version ultérieure

Les quatre notes de conception inscrites par Jo après la 0.2.2 ne sont pas intégrées à la 0.2.3 :

1. Paiement direct signalé comme lacune (cas 07) : non respecté dans cette mesure.
2. Principes et interdiction du fractionnement même avec une dispense (cas 15) : le refus explicite du
   fractionnement manque toujours.
3. STOP égalité seulement sur une demande de faveur (cas 12) : pas de STOP dans cette mesure.
4. « Texte intégral lu » seulement si la trace le montre (cas 09) : mention absente dans cette mesure.

Pour les cas 09 et 12, une seule mesure ne prouve pas que le point est réglé.

Pistes non décidées :

- Préciser les événements qui font partir le délai du référé contractuel (cas 17).
- Clarifier quand une page renvoyée peut servir de source (cas 01, 06, 12, 15 et 16).
- Revoir le déclenchement de la BASCULE dirfi-fpt dans les réponses où aucun attendu ne la prévoit
  (cas 02, 12, 14, 15, 22 et 26).

Restent aussi à faire : une relecture par un praticien et une qualification séparée du plugin et de ses
coactivations. Aucune de ces corrections n’est appliquée au runtime mesuré.

**Relecture praticien en attente ; `publication_ready=false` ; `plugin_qualified=false`.**
