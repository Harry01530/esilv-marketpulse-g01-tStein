# TD13 - CI/CD et versionnement automatique

## 1. Integration continue

- Workflow : .github/workflows/ci.yml
- Python 3.12.
- Ruff : regles E, F, I, B et UP.
- Verification du lint et du formatage.
- Job test execute uniquement apres le succes du lint.
- Construction automatique de l'image Docker.

## 2. Tests unitaires

13 tests unitaires repartis dans :
- tests/test_analytics.py
- tests/test_daily_returns.py

Couverture :
- Cas nominaux.
- Valeurs connues.
- Cas limites.
- Cas d'erreur.
- Bonus pytest.fixture.
- Bonus pytest.mark.parametrize.

Resultat final : 13 passed.

## 3. Validation des echecs volontaires

Lint :
- Ajout volontaire d'un import os inutilise.
- Erreurs F401 et I001.
- CI rouge, puis verte apres correction.
- PR #30.

Tests :
- Remplacement volontaire d'une soustraction par une addition.
- Ruff reste vert.
- Pytest : 4 failed, 7 passed.
- Retour au vert apres correction.
- PR #31.

## 4. Livraison continue

- Workflow : .github/workflows/release.yml
- Reutilisation du workflow ci.yml.
- Publication Docker sur GitHub Container Registry.
- Publication sur main apres succes de la CI.
- Image Docker testee lors du TD13 initial.

## 5. Versionnement automatique

Script executable : scripts/next_version.sh.

Le script analyse les Conventional Commits depuis le dernier tag.

- fix: increment PATCH.
- feat: increment MINOR.
- feat!: increment MAJOR.
- docs, test, ci et chore: aucun nouveau tag.

Les nouveaux tags sont generes sans prefixe v.
Les anciens tags sont conserves pour respecter l'historique.

## 6. Validation SemVer

| PR | Type | Resultat |
|---|---|---|
| #32 | ci: | Aucun tag |
| #33 | feat: | 1.1.0 |
| #34 | fix: | 1.1.1 |
| #35 | docs: | Aucun tag |
| #37 | feat!: | 2.0.0 |

Les trois nouveaux tags sont annotes et crees automatiquement
par github-actions[bot].

## 7. Contributions personnelles

- Dockerfile et publication GHCR : PR #24.
- Premier versionnement automatique : PR #28.
- Configuration Ruff : PR #30.
- Tests unitaires : PR #31.
- Nouveau workflow Release : PR #32.
- Rendements journaliers : PR #33.
- Gestion des instruments differents : PR #34.
- Documentation CI/CD : PR #35.
- Changement incompatible return_pct : PR #37.

## 8. Liens de validation

Lint en echec :
https://github.com/Harry01530/esilv-marketpulse-g01-tStein/actions/runs/48506773252

Tests en echec :
https://github.com/Harry01530/esilv-marketpulse-g01-tStein/actions/runs/48508910283

MINOR :
https://github.com/Harry01530/esilv-marketpulse-g01-tStein/actions/runs/48513685327

PATCH :
https://github.com/Harry01530/esilv-marketpulse-g01-tStein/actions/runs/48515933539

Documentation sans tag :
https://github.com/Harry01530/esilv-marketpulse-g01-tStein/actions/runs/48743105583

MAJOR :
https://github.com/Harry01530/esilv-marketpulse-g01-tStein/actions/runs/48746533251

## 9. Captures justificatives

Validation initiale du 27 novembre :
- capture_ci.png
- capture_cicd_success.png
- capture_docker_dashboard.png
- capture_docker_terminal.png
- capture_ghcr.png
- capture_automatic_tag.png
- capture_versions.png

Validation de la version corrigee :
- capture_lint_failure.png
- capture_test_failure.png
- capture_minor.png
- capture_patch.png
- capture_docs_no_tag.png
- capture_major.png
- capture_merge_blocked.png

## 10. Etat final

- Ruff : All checks passed.
- Pytest : 13 passed.
- Docker build et publication : Success.
- Version validee : 2.0.0.
- Resultats financiers historiques preserves.
- Protection de main : activee, avec lint et test obligatoires.
- Blocage obligatoire du merge : valide avec la PR #43.
- Reviews demandees sur les PR correctives, sans approbation
  enregistree avant leur fusion.


## 11. Validation de la protection de main

- Approbation obligatoire avant fusion.
- Controles lint et test obligatoires.
- PR #40 : approbation de Stein avant fusion.
- PR #43 : ajout temporaire d'un test volontairement incorrect.
- Ruff : succes.
- Pytest : 1 failed, 13 passed.
- Erreur attendue : assert 6 == 999.
- Fusion bloquee : test obligatoire en echec et absence d'approbation.
- PR fermee sans fusion et branche distante supprimee.
- Aucun test incorrect integre dans main.
- Validation finale : 13 passed.

Preuves :
- https://github.com/Harry01530/esilv-marketpulse-g01-tStein/pull/40
- https://github.com/Harry01530/esilv-marketpulse-g01-tStein/pull/43
- capture_merge_blocked.png
