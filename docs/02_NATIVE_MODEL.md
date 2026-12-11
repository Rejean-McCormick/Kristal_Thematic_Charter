# Modèle natif proposé
`thematic_concept_catalog`: une hiérarchie de navigation (dimensions → domaines → thèmes), avec identifiants locaux D01–D04, T01–T16 et Txx.yy. Les labels et définitions par langue représentent ces identités; ils ne les définissent pas par leur orthographe. La navigation n’affirme pas une relation ontologique formelle de sous-classe. Une association documentaire peut cibler plusieurs thèmes, ou aucun.

## Contrat logique de domaine proposé
- Artefact : `urn:kristal:charte-universelle:referentiel-thematique`.
- Contrat local : `charte-universelle.referentiel-thematique`, version `0.1.0`.
- Payload : document `koa-charter-draft/0.1`, tel que livré, validé par `tests/validate_charte.py`.
- Engagement : `compute-json-jcs`, profil natif `kristal.logical/jcs-sha256-v1` via le Kit.
- Identité de concept locale au state_ref `urn:kristal:state:charte-universelle` ; ne pas supposer que Txx.yy est global ni un KQ. Les consommateurs conserveront ce state_ref, l'identifiant du thème et la version.
- Lors d’une révision, ne pas recycler les identifiants; documenter les fusions, scissions et retraits. Un identifiant local n’est pas une admission dans un registre v11.

Ce contrat est une proposition spécifique au domaine, pas une nouvelle norme du Framework. Le profil v11 est opt-in et n’est pas activé. Un éventuel mapping KQ/KP ou SKOS exige une revue distincte.
