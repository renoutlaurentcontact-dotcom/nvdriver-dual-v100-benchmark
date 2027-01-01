# Redonner une seconde vie à deux Tesla V100 PCIe avec NVDriver

**Laurent Renout — projet personnel, réalisé avec l'assistance d'agents IA.**  
Campagnes locales du 30 décembre 2026 au 1er janvier 2027 sur un Lenovo ThinkStation P910.

[English summary](README.en.md)

## Mon objectif

Je suis entrepreneur dans la rénovation et passionné d'informatique. J’ai voulu exploiter des cartes graphiques anciennes pour l'intelligence artificielle locale, sans remplacer systématiquement le matériel. J’ai imaginé les adaptations de mon pilote pour ma configuration, défini les objectifs, dirigé les développements assistés par IA, supervisé les essais et validé les résultats. Mon travail porte sur l’adaptation locale du pilote et ses essais ; NVDriver d’origine reste crédité à ses mainteneurs.

## Principaux résultats

| Domaine | Résultat local |
|---|---|
| Matériel | deux Tesla V100 PCIe de 32 Gio, ECC actif |
| Pilote | adaptation locale NVDriver 0.5.0 |
| Compilation et tests | 5 656 tests Rust réussis, 169 ignorés, zéro échec |
| Communications inter-GPU | 9,828 et 9,800 Go/s, PCIe direct mesuré séparément par sens |
| Calcul FMA et MMA (30/12) | +10,37 à +10,44 % de débit des noyaux à 1 425 contre 1 290 MHz, HBM à 1 107 MHz |
| Campagne calcul | 29 412 exécutions chronométrées, 24 séries, résultats confrontés à une référence |
| Profil retenu (31/12) | 1 425 MHz cœur cible / 1 053 MHz HBM sur les deux cartes, ECC et protections conservés |

À 1 107 MHz HBM, trois erreurs non corrigibles Xid 48 ont été documentées sur la première carte. Le choix du profil à 1 053 MHz est une mesure prudente ; il ne signifie pas que le défaut mémoire physique a été réparé.

## Pourquoi séparer fréquence de calcul, mémoire et communication ?

Le résultat de calcul est issu des noyaux FMA (arithmétique flottante) et MMA (multiplication matricielle FP16 avec accumulation FP32), testés simultanément sur les deux GPU. Il n'est pas transposable directement au débit d'un modèle de langage.

La communication a été mesurée à part : sept lectures croisées de 8 Mio par direction, comprenant le calcul de transformation, l'écriture locale et la synchronisation, avec comparaison octet par octet. Ce n'est ni du NVLink, ni une mesure du débit simultané dans les deux sens, ni le débit PCIe brut.

Le profil final a conservé la capacité de communication directe établie sur cette plateforme. Le test initial du 30/12 était temporaire et son état de protection initial avait été restauré. Aucune recette de modification de l'isolation DMA n'est fournie ici.

## Vérifier et approfondir

```sh
python3 recalculate.py
sha256sum -c SHA256SUMS
```

[Mesures](BENCHMARKS.csv) · [Méthode](METHODOLOGY.md) · [Rapport ECC](ECC.md) · [Limites](LIMITATIONS.md) · [Provenance](PROVENANCE.md) · [Attribution et licences](LICENSE-NOTICES.md)

**Statut : publication documentaire.** Ni le pilote ni des scripts de réglage matériels ne sont distribués. Ce dossier ne contient aucun binaire, aucun correctif brut ni journal privé. Les chiffres ci-dessus décrivent des essais locaux et non une qualification universelle du matériel.

## Reconstruction et reproduction

[Guide de reconstruction et de qualification (FR/EN)](REPRODUCTION.md) : versions exactes, modifications de source, données de compilation, paramètres et limites de reproduction.
