# TD13 - CI/CD et version automatique

## Objectif

Automatiser les vérifications du code et la gestion
des versions du projet MarketPulse.

## Ruff

Vérification de la qualité du code Python.

    ruff check src tests

## Pytest

    python -m pytest tests -v

Six tests unitaires ont été validés :

- Calcul du rendement
- Calcul de la base 100
- Performance relative
- Alignement des séries
- Liste vide
- Prix initial nul

## GitHub Actions

Le workflow CI automatise les vérifications Ruff
et les tests Pytest.

Résultats :
- Branche : Yassine
- CI : 36
- Commit : 6c3c178
- Statut : Success
- Durée : 33 secondes

## Versionnement SemVer

- fix : PATCH
- feat : MINOR
- feat! : MAJOR

## Release

Le workflow collectif automatise la publication
des images Docker et la création des tags Git.

Plusieurs exécutions réussies ont été observées
sur la branche main.

## Conclusion

Les six tests unitaires et la CI personnelle
ont été validés.

Le workflow Release est issu du travail collectif.
Le test individuel du script SemVer et la protection
de main restent à confirmer.
