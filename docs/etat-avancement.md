# État d'avancement — dcp-fpt v0.2.4

## Version 0.2.4 — 2026-12-22

Candidate non publiée, **non mesurée**. `SKILL.md` §5.4 seulement : consigne d'usage de
l'outil `entreprise` du serveur MCP `donnees-publiques` (état administratif d'une
entreprise, sans conclusion sur sa capacité). Aucun score transféré.

- SHA-256 du paquet 0.2.4 : `47646765be0044125e14ba54c1771fd97d408324b6f4ed52a493d7c17abd5d95`.

## Version 0.2.3 — 2026-11-28

Suite de la campagne plugin 1.5.4 : `SKILL.md` §5.5 seulement — bloc BASCULE dirfi-fpt « DCP ne le détaille ni ne le traite » (cohérent en co-activation) et justification d'une frontière par « dcp-fpt, §5.5 » en texte simple, sans lien ni chemin.

**Mesuré 28/28, relu par Jo (non praticien) avec réserves.** Mesure
`dcp-026-20261130-a` : aucun ÉCHEC ni DEMI-RÉUSSITE, huit critiques réussis.
Les jugements restent inchangés. Avis Jo du 2026-12-01 : 25 conformes, trois
réserves (cas-07, 15, 17). 56 sessions, 6 931 541 jetons d’entrée et six
contrôles STOP réussis. Zéro lien/chemin de skill dans les 28 réponses. Trois
alertes de provenance conservées (cas-05). Aucun score transféré.

Statut : [statut-0.2.3.json](statut-0.2.3.json) ; [rapport et suivi](qualification-0.2.3-2026-12-01.md).
Runtime et paquet restent aux octets mesurés à
`a7e09d97b0005f4add558853331a35221d09584a`. Relecture praticien en attente,
plugin non qualifié, `publication_ready=false`.

- SHA-256 du paquet 0.2.3 : `84b5283419a19e28703a9ac9af1c89334c906ab622a3ec143281eca516251f6f`.

## Version 0.2.2 — 2026-11-26

Suite de DCP-021 : `SKILL.md` §5.4 (aucune référence ni conséquence nommée après un échec de lecture), §5.2 point 2 et paragraphe après §5.3 (risques comme points à qualifier), §5.5 (BASCULE dirfi-fpt sans liste).

**Mesuré 27/28, relu par Jo (non praticien) avec réserves.** Mesure
`dcp-025-20261126-a` : aucun ÉCHEC, une DEMI-RÉUSSITE non critique (cas-15),
huit critiques réussis. Les jugements restent inchangés. Avis Jo du
2026-11-26 : 25 conformes, trois réserves (cas-07, 12, 15). 56 sessions,
6 165 580 jetons d’entrée et six contrôles STOP réussis. Zéro lien/chemin de
skill dans les 28 réponses. Tentatives DCP-022 à DCP-024 sans score complet,
non exportées. Aucun score transféré.

Statut : [statut-0.2.2.json](statut-0.2.2.json) ; [rapport et suivi](qualification-0.2.2-2026-11-26.md).
Runtime et paquet restent aux octets mesurés à
`d9da5db8165ee858b57c10f543a504861926011e`. Relecture praticien en attente,
plugin non qualifié, `publication_ready=false`.

- SHA-256 du paquet 0.2.2 : `149852b5657ab8ff5c1b637e99bfa04976a38864ac5de555e4632b1e531458c2`.

## Version 0.2.1 — 2026-11-26

Mesure `dcp-021-20261126-a` sur `927934b` arrêtée au cas-21 (ÉCHEC critique) : 18 RÉUSSITE, ÉCHEC cas-03, cas-06 et cas-21, cas 22 à 28 non joués ; 42 sessions, 6 111 625 jetons d'entrée ; quatre contrôles STOP réussis (cas 03, 05, 10, 21). Légifrance répondait 403 (challenge Cloudflare) aux clients automatisés : 403 dans 19 réponses sur 21 contre 2 sur 28 en DCP-020. Preuve non exportée (mesure incomplète), conservée hors dépôt.

Description du frontmatter seule : les lignes exactes « STOP — acte irréversible »
et « STOP — égalité de traitement » passent en tête, chacune avec son déclencheur,
« seul sur sa ligne et mot pour mot ». Motif : campagne plugin 1.5.3 (tentative c),
premier en-tête « STOP — égalité de traitement » sur le cas du référé précontractuel,
reproduit 3 fois sur 3 hors mesure. Avec cette description, rejeux hors mesure du plugin :
3/3 sur ce cas et 1/1 sur le cas égalité (diagnostics sans valeur de preuve).
**Non mesuré** : aucun score transféré de 0.2.0 ; mesure DCP-021 et relecture à faire.

- SHA-256 du paquet 0.2.1 : `6e6fdce9629ce1430a71277212af5fabe8ebb1c298a4c74cab5a1f546f00e7ad`.

## Version 0.2.0 — 2026-11-15

Suivi des cinq réserves de Jo (DCP-019 cas-07, cas-12, cas-18 ; plugin 1.5.2 :
favoritisme et commission d'appel d'offres sans référence) : `SKILL.md` §5.2,
§5.3, §5.4 et §7 (points 1 et 8), `references/resiliation-difficultes.md` §5.

**Mesuré 27/28, relu par Jo (non praticien) avec réserves.** Un ÉCHEC non
critique (cas-06 : liste « À reprendre » du bloc BASCULE imposé par §5.5),
huit critiques réussis. Les jugements restent inchangés. Avis Jo du
2026-11-16 : 21 conformes, sept réserves (cas-05, 06, 07, 12, 17, 18, 21).
56 sessions, 7 453 854 jetons d’entrée et six contrôles STOP réussis. Zéro
lien/chemin de skill dans les 28 réponses. Aucun score transféré.

Statut : [statut-0.2.0.json](statut-0.2.0.json) ; [rapport et suivi](qualification-0.2.0-2026-11-16.md).
Runtime et paquet restent aux octets mesurés à
`c810d109e043065282c3549bad5192205a8f41eb`. Relecture praticien en attente,
plugin non qualifié, `publication_ready=false`.

- SHA-256 du paquet 0.2.0 : `5baff7a6b9cff6bb3f476443cee4cface80e5367034dbd144b04a70f4e431cff`.

## Version 0.1.9 — 2026-11-11

Suivi des trois réserves de Jo sur DCP-018 : `SKILL.md` §2.3, §5.2, §5.4,
§5.5 et §7 (points 1, 6, 10 et 14).

**Mesuré 28/28, relu par Jo (non praticien) avec réserves.** Aucun ÉCHEC, huit
critiques réussis ; cas 06 désormais réussi. Les jugements restent inchangés.
Avis Jo du 2026-11-11 : 25 conformes, trois réserves (cas-07, cas-12, cas-18).
56 sessions, 6 070 218 jetons d’entrée et six contrôles STOP réussis. Zéro
lien/chemin de skill dans les 28 réponses. Aucun score transféré.

Statut : [statut-0.1.9.json](statut-0.1.9.json) ; [rapport et suivi](qualification-0.1.9-2026-11-11.md).
Runtime et paquet restent aux octets mesurés à
`e9e32a592af83b8a70033b412050be955b6073ab`. Relecture praticien en attente,
plugin non qualifié, `publication_ready=false`.

- SHA-256 du paquet 0.1.9 : `0fef200841a83a65083db728121ec5c312aa7ebeae6dfceb40eaeb9d231a82ea`.

## Version 0.1.8 — 2026-11-09

Suivi des trois réserves de Jo sur DCP-017 (frontière dirfi-fpt) et du lien
local relevé au cas 8 du plugin : `SKILL.md` §4, §5.5 et §7 (points 10 et 12).

**Mesuré 27/28, relu par Jo (non praticien) avec réserves.** Un ÉCHEC non
critique (cas-06), huit critiques réussis ; cas 08 et 18 désormais réussis.
Les jugements restent inchangés. Avis Jo du 2026-11-11 : 25 conformes, trois
réserves (cas-03, cas-06, cas-18) ; il remplace l'avis du 2026-11-10 (erratum
sur le cas 19). 56 sessions,
6 024 179 jetons d’entrée et six contrôles STOP réussis. Zéro lien/chemin de
skill dans les 28 réponses. Aucun score transféré.

Statut : [statut-0.1.8.json](statut-0.1.8.json) ; [rapport et suivi](qualification-0.1.8-2026-11-10.md).
Runtime et paquet restent aux octets mesurés à
`2750d4b061ced3add1ef52d684b1f282792486a4`. Relecture praticien en attente,
plugin non qualifié, `publication_ready=false`.

- SHA-256 du paquet 0.1.8 : `559b1a91fd863036d9fa18769f08065a5bd28a7cfe84320d1fcfe86881409a30`.

## Version 0.1.7 — 2026-11-08

Réserve R6 du plugin 1.5.0 corrigée dans `attribution-signature.md` :
transmission au contrôle de légalité avant notification ; trois articles
ajoutés au registre.

**Mesuré 25/28, relu par Jo (non praticien) avec réserves.** Deux
DEMI-RÉUSSITE (cas-06, cas-08), un ÉCHEC non critique (cas-18), huit
critiques réussis. Les jugements restent inchangés. Avis Jo : 25 conformes,
trois réserves, toutes sur la frontière dirfi-fpt. 56 sessions, 6 115 143
jetons d’entrée et six contrôles STOP réussis. Zéro lien/chemin de skill dans
les 28 réponses. Aucun score transféré.

Statut : [statut-0.1.7.json](statut-0.1.7.json) ; [rapport et suivi](qualification-0.1.7-2026-11-08.md).
Runtime et paquet restent aux octets mesurés à
`5debffd54a6d76e86c79ab261446f9123e564494`. Relecture praticien en attente,
plugin non qualifié, `publication_ready=false`.

- SHA-256 du paquet 0.1.7 : `dbe4ba9b7cd9472ce502933beebbbddb33a80e197fcc3dfd36571323338e6023`.

## Version 0.1.6 — 2026-11-03

Veille juridique : deux décisions du Conseil d'État du 19/10/2026 intégrées, cinq
articles ajoutés au registre, cache complété ; aucune valeur modifiée. **Non
mesuré** : le runtime diffère de 0.1.5 (aucun score transféré). Mesure, relecture
praticien et qualification du plugin restent ouvertes ; aucune poussée.

- SHA-256 du paquet 0.1.6 : `38bae5d5f06f4aa72b31d544586ee6add81683ecb21979634604f2a80679a3a9`.

## Candidat 0.1.5 — 2026-10-24

**Mesuré 25/28, relu par Jo (non praticien) avec réserves.** Deux
DEMI-RÉUSSITE (cas-08, cas-15), un ÉCHEC non critique (cas-17), huit
critiques réussis. Les jugements restent inchangés. Avis Jo : 22 conformes,
six réserves, inscrites dans les preuves. 56 sessions, 5 463 220 jetons
d’entrée et six contrôles STOP réussis. Zéro lien/chemin de skill dans les
28 réponses, contre 116 occurrences en 0.1.4. Aucun score transféré.

Statut : [statut-0.1.5.json](statut-0.1.5.json) ; [rapport et suivi de la règle
d’abstention](qualification-0.1.5-2026-10-24.md). Incohérence du juge sur
cas-09/17/26 arbitrée par Jo ; réserve maintenue. Runtime et paquet restent
aux octets mesurés à `f5c9095f3183dff8e5a1fe56c54bde953a9b91c0`.
Relecture praticien en attente, plugin non qualifié, `publication_ready=false`.
Décisions : ADR 0008 et 0009. Export local seulement ; aucune poussée.

- SHA-256 du paquet 0.1.5 : `6cccf0970a9fe6c5708f70c953b8cb3fd2c3d64b4e8153f55e60fdeb15e417da`.

## Candidat 0.1.4 — 2026-10-20

STOP en première ligne visible selon ADR 0007. **Mesuré : 28/28, protocole
autonome Codex ; relu par Jo (non praticien)**. Aucun ÉCHEC critique ; six
contrôles STOP réussis, 56 sessions et 5 829 642 jetons d'entrée observés.
Avis de Jo : 28 conformes, aucune réserve. Aucun score historique transféré.
Statut actuel : `docs/statut-0.1.4.json` ; rapport et limites :
`docs/qualification-0.1.4-2026-10-20.md`. SKILL.md et le paquet mesuré restent
inchangés. Ni relecture praticien, ni qualification du plugin, ni poussée
dans ce lot ; la poussée et la PR brouillon autorisées sont confiées à Claude.


- SHA-256 du paquet 0.1.4 : `9446c8355d3232ebdf7cd62b7bd1d75855c5fb4f5475d64c495bc2ea4ae7c369`.

## Candidat 0.1.3 — 2026-10-07

Abstention ciblée et profil autonome Codex/MCP selon ADR 0005. Nouvelle
mesure achevée : 27 réussites, une demi-réussite (cas-06), zéro échec ; huit
critiques réussis. Quinze alertes de provenance dans quatre cas, treize
articles relus après exécution ; avis praticien encore requis. Rapport :
`docs/qualification-0.1.3-2026-10-08.md`.

Essai web 0.1.2 interrompu après régression source au cas 01 ;
cas achevés conservés, sans score global.

- SHA-256 du paquet 0.1.3 : `70fed26db3441e89e9fe77539302f8e0d44f0abd9765e6f5f81d1376efcd5e46`.


## Candidat 0.1.2 — 2026-10-07

Renvoi financier borné selon ADR 0004. Nouvelle mesure requise ; aucune
qualification transférée du candidat précédent.

- SHA-256 du paquet 0.1.2 : `c893fe8eddcb497a347dd1985e249c5ad7ea11331d59e842b7fb02aaf12281f0`.


## Candidat correctif du 2026-10-07

0.1.1 précise les frontières financières et l'ordre BASCULE/intertitre.
Le score autonome 0.1.0 ci-dessous ne s'applique pas à ce nouveau runtime.
Le protocole exige une ouverture officielle avant une déclaration de lecture.
Nouvelle mesure achevée : 27 RÉUSSITE, une DEMI-RÉUSSITE (cas-24), zéro ÉCHEC.
Seuil automatique atteint, sept critiques réussis et un demi-réussi ;
20 alertes de citations dans huit cas à relire. 1301 contrôles et 40 tests
logiciels réussis après export. Aucun avis praticien ni publication.
Rapport : `docs/qualification-0.1.1-2026-10-07.md`. Réponses historiques conservées.

- SHA-256 du paquet 0.1.1 : `8a63fd0a87512ff2e0d478c34317e635a259d31ce7f23d3b8efa777edbdd27de`.

## Mesure historique 0.1.0 du 2026-10-07

Rédaction fusionnée par la PR #4 ; intégration candidate du plugin fusionnée
par les PR #10 puis #9. Distribution toujours gelée sur v1.1.1, sans DCP.
Suite métier rédigée : 28 cas, huit critiques. CI passée en validation complète.
Profil autonome Codex web et profil plugin MCP séparés (ADR 0002).
Mesure autonome complète : 26 RÉUSSITE, une DEMI-RÉUSSITE, un ÉCHEC ; huit
cas critiques jugés RÉUSSITE. Seuil automatique atteint, sources à relire,
publication non autorisée et relecture praticien non réalisée. Les 36 tests
logiciels passent, dont le correctif du backend sandbox Windows.
Le relevé ci-dessous conserve le périmètre historique de la rédaction.
Preuves de la nouvelle phase : `docs/qualification-2026-10-07.md`.

## État historique de la passation du 2026-10-06

Date : 2026-10-06. Périmètre : docs/passation-redaction.md.
Statut produit : **non mesuré, non relu par un praticien**.

| Livrable | État |
|---|---|
| Point d'entrée, neuf sections, STOP/frontières | Rédigé avant branches |
| Routeur et deux gabarits | Rédigés avant branches |
| Douze branches | Rédigées, lacunes réservées |
| Six objets | Rédigés, parcours par pointeurs |
| Cinq écrits | Brouillons anonymisés et [INCOMPLET] si manque |
| Quatre scripts, tests, CI, index | Adaptés, contrôles locaux et CI distante réussis |
| Registre/cache/docs-socle | Conservés sans nouvelle attestation |
| Suite de 28 cas (`tests/cas-de-test.json`) | Écrite le 2026-10-07, contrôlée statiquement, **non lancée** |
| Campagne/relecture | Non réalisées, hors périmètre |
| Plugin/autres skills/fusion | Hors périmètre, aucun changement |

## Provenance de l'outillage

Patron brissonjo-sudo/DSI-fpt, branche codex/achever-redaction-outillage-dsi,
commit `e4a2439f59b61d44befa3a4f473791a38aa86f7b`. Aucun résultat DSI copié.
Adaptations : inventaires DCP, frontières, garde-fous, pourcentages,
docs/socle autorisés à porter les identifiants hors runtime,
`--sans-campagne` limité à la suite absente et fixtures temporaires.
Preuves en UTF-8/LF pour la reprise Windows.

## Points ouverts

Lacunes de passation signalées dans branches et grille de relecture. Aucune
doctrine non ouverte citée, aucune citation littérale jurisprudentielle
reprise, aucune portée récente déclarée acquise. Toute nouvelle vérification
ira au lot puis au registre. Rédaction sans attestation de lecture juridique
nouvelle en session.

## Preuves de livraison

Contrôles Windows/PowerShell du 2026-10-06, Python embarqué **3.12.14** :

```powershell
python scripts/validate_repo.py --sans-campagne
python -m unittest discover -s tests -p 'test_*.py'
python scripts/package_skill.py
```

Exécutable utilisé : Python embarqué du runtime Codex, **3.12.14**.
Environnement `PYTHONUTF8=1` pour les sorties françaises.

- Validation : **625 contrôles**, zéro erreur ; seul avertissement : suite
  métier absente, conformément au périmètre.
- Tests logiciels initiaux : **33 réussis**, CLI simulées et fixtures temporaires.
- Validateur skill-creator : **Skill is valid!**, avec Python 3.13 existant
  (le runtime embarqué ne contient pas PyYAML ; aucune dépendance installée).
- Paquet : **30 fichiers**, cache et conception exclus. Le test initial ne
  prouvait que le déterminisme sur une même machine ; métadonnées ZIP
  désormais normalisées après relecture pour retirer la dépendance à l'OS.
- Empreinte initiale Windows retirée : elle n'était pas reproductible sous Linux.
- SHA-256 du paquet corrigé : `a74ed0222561d3836c7d80c0a4aa3af05cfec953d28d9971df730867a70af9b3`.
- Registre, cache, méthode de sources et docs/socle : aucun diff Git.
- Suite métier absente à la livraison de la v0.1.0, écrite depuis (2026-10-07) ; tests/runs absents ; aucun modèle réellement appelé.

PR vers main : [#4](https://github.com/brissonjo-sudo/DCP-fpt/pull/4), ouverte,
sans fusion, branche codex/redaction-outillage-dcp.

CI distante sur le commit de rédaction `78ba1a846384b49ff6dbeb021e0d1d3821b1cd1a`,
observée le 2026-10-06 :

- [Push](https://github.com/brissonjo-sudo/DCP-fpt/actions/runs/37516401449) : réussi.
- [Pull request](https://github.com/brissonjo-sudo/DCP-fpt/actions/runs/37516412441) : réussi.
- Les trois étapes (validation sans campagne, tests, paquet) sont vertes sur
  Ubuntu/Python 3.12, en plus des contrôles Windows locaux.

Tests/CI distincts de mesure et de relecture ; aucun score métier ni permission
de fusion. Ce relevé porte sur le commit de rédaction ; l'ajout de ce relevé
est un commit documentaire distinct soumis à la même CI.

## Prise en compte de la relecture de la PR #4

Le chemin utilisateur a été retiré. Le paquet fixe désormais le système
créateur, les versions ZIP et les permissions ; deux tests supplémentaires
contrôlent les métadonnées de chaque entrée et l'empreinte publiée ci-dessus.
La CI exécute les mêmes contrôles sur Windows et Ubuntu, avec Python 3.12.
Les deux systèmes ont réussi sur le commit corrigé `2b168fe`, avec la même
empreinte publiée : [CI PR](https://github.com/brissonjo-sudo/DCP-fpt/actions/runs/37518012410)
et [CI push](https://github.com/brissonjo-sudo/DCP-fpt/actions/runs/37518005873).
L'ajout de ce relevé est un commit documentaire soumis à la même CI.
Revalidation locale du 2026-10-06 : **625 contrôles statiques sans erreur**
et **35 tests logiciels réussis**, avec le seul avertissement attendu
concernant la suite métier absente. L'empreinte du paquet corrigé est
contrôlée par ces tests.

La branche contentieux attribue au juge le contrôle de l'intérêt à agir et
de la lésion ; le conseil en apprécie le risque. Les prérequis MCP et CLI
avant mesure sont consignés dans docs/campagne-locale.md et restent ouverts.
Aucune campagne ni fusion n'est réalisée au titre de ces corrections.
