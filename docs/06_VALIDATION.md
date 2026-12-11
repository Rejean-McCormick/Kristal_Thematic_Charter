# Validation locale et admission explicite
Avant toute opération : lire la proposition et les limites épistémiques. Dans le dossier du Kristal :

```powershell
py -3 tests/validate_charte.py
py -3 tools/kristal.py check .
```

## Après décision explicite du propriétaire uniquement
L’admission suivante enregistre la proposition exacte en tant que référentiel pilote. Ne pas utiliser `-Force` pour écraser un artefact existant. Arrêter si une commande échoue.

```powershell
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
if (Test-Path .\canon\domain\referentiel-thematique.json) { throw 'Artefact déjà présent : ne pas écraser' }
Copy-Item .\derived\proposals\charte-universelle-v0.1.json .\canon\domain\referentiel-thematique.json
py -3 tests/validate_charte.py --admitted
py -3 tools/kristal.py register-artifact . --file canon/domain/referentiel-thematique.json --artifact-id urn:kristal:charte-universelle:referentiel-thematique --contract-id charte-universelle.referentiel-thematique --contract-version 0.1.0
py -3 tools/kristal.py check .
py -3 tools/kristal.py build-v9 . --with-ai
py -3 tools/kristal.py check-ai .
```

Le test de domaine avant enregistrement vérifie le payload exact, pas l'autorité du propriétaire. Le build ne publie rien. Si un échec arrive après la copie ou l'enregistrement, inspecter l'état avant de recommencer. Le Kit est celui du SMARTDUMP fourni; qualification indépendante requise avant toute publication. La version 0.1 devra ensuite être éprouvée sur des passages choisis de corpus différents.
