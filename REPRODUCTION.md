# NVDriver 0.5.0 : reconstruction et qualification sur deux Tesla V100 PCIe

## Français

### 1. Périmètre et source

Configuration expérimentale : deux Tesla V100 PCIe de 32 Gio, architecture GV100/SM70, station bi-Xeon, liens PCIe 3.0 ×16. Le code pilote, le réglage de fréquences et les mesures de calcul et de communication sont trois sujets distincts. Ce guide n'est pas un installateur ni une certification de production.

Base : [NVDriver v0.5.0](https://github.com/nvdriver/nvdriver/releases/tag/v0.5.0), archive source `nvdriver-dkms-0.5.0.tar.gz`.
SHA-256 : `355414c74d34e969febf2c657b9ddb8d39c331ffee8accdb960d4ef5ae78d780`.

Le correctif local minimal a été retrouvé : 9 739 octets, 232 lignes.
SHA-256 vérifié : `8158c7b2976004e0644ba392dbaed5d202410a072880dd1b31d8a81d4719ccf1`.
Son application à blanc a réussi sur les deux fichiers d'origine extraits de l'archive officielle. Le fichier du correctif n'est pas distribué ici ; cette empreinte identifie la version historique, elle ne permet pas à elle seule de reconstruire son contenu.

### 2. Modifications à reproduire dans les sources

Deux fichiers sont concernés :

- `src/nvidia/src/gpu/gv100_p0_boost.rs` : limiter XBAR à 1 200 MHz ; plafonner SYS à son état courant et préserver les diviseurs SYS/HUB. Vérifier la lecture effective des horloges après chaque transition ; restaurer l'état antérieur si l'écriture ne prend pas effet. Appliquer les mêmes invariants en cas de réduction thermique.
- `src/nvidia/kernel/pmu_bringup.rs` : sélectionner cette politique dans les chemins GV100 de boost, de reprise et de suivi thermique (quatre points d'appel). Conserver les temporisations, seuils et mécanismes de repli d'origine.

Les limites NVD, de tension, de puissance et thermiques restent celles de l'amont. Ne pas modifier les protections DMA, IOMMU, ECC, ni la gestion des pages retirées. Ajouter des tests simulés vérifiant les transitions thermiques et le repli, ainsi qu'une requête d'horloge dont l'écriture paraît réussie mais ne prend pas effet. Ces invariants décrivent l'adaptation ; une implémentation indépendante doit être relue et testée. Elle n'est pas nécessairement identique au correctif historique.

Licence amont : MIT ([dépôt NVDriver](https://github.com/nvdriver/nvdriver)), notice QuixiAI / Eric Hartford 2026 à conserver. Une éventuelle distribution du correctif source doit conserver les mentions applicables et préciser les droits sur les contributions locales. Ni binaires du pilote, ni microprogrammes, ni dépendances tierces ne sont distribués ici.

### 3. Compilation isolée

Dans une VM de compilation sans GPU, utiliser l'archive officielle vérifiée, le noyau Linux 7.0.0-44-generic avec ses en-têtes et symboles correspondants, l'ABI 580, Rust 1.100.0 et GCC 13.3.0. Préparer les dépendances hors ligne conformément à la version amont. Vérifier l'archive avant extraction. Dans le répertoire de travail de la VM :

```sh
sha256sum nvdriver-dkms-0.5.0.tar.gz
tar -xzf nvdriver-dkms-0.5.0.tar.gz
cd nvdriver-0.5.0
rustc --version
gcc-13 --version
test "$(uname -r)" = "7.0.0-44-generic"
```

Effectuer la modification de la section 2 sur une copie de travail. Avec un correctif source validé, vérifier d'abord son application à blanc avant de l'appliquer à cette copie, jamais au pilote en cours d'utilisation.

Après revue des modifications et préparation des dépendances, les options de construction historiques sont :

```sh
CARGO_NET_OFFLINE=true make -j8 modules KERNEL_UNAME=7.0.0-44-generic TARGET_STOCK_ABI=580
python3 tools/check_kernel_module.py
modinfo -F vermagic kernel-open/nvidia_rs.ko
modinfo -F version kernel-open/nvidia_rs.ko
sha256sum kernel-open/nvidia_rs.ko
```

Empreinte du module historique : `67be03acf6b1ea898bf6fb4ff582c430d299e29394604751908a987f0932f126`. Une nouvelle empreinte dépend de l'environnement ; elle ne constitue pas à elle seule un test fonctionnel. La campagne historique a enregistré 5 656 tests Rust réussis, 169 ignorés, zéro échec ; 51 contrôles simulés d'horloges GV100 incluent les deux tests spécifiques. Chargement/retrait réussi dans une VM sans GPU. Aucun nouveau build ni chargement matériel n'a été exécuté pour documenter cette procédure.

### 4. Paramètres historiques et qualification

Les consignes observées après abandon de 1 107 MHz HBM à la suite d'incidents ECC : 1 425 MHz cœur cible et 1 053 MHz HBM2 ; NDIV cœur par carte 190, HBM par carte 78, consigne mémoire globale 0 ; tension automatique. Ce ne sont pas des réglages universels. Conserver ECC actif, pages retirées exclues, ventilation, limites thermiques, puissance nominale et isolation DMA. Si une protection abaisse une fréquence, ne pas la réimposer.

Pour un nouvel essai : sauvegarder la configuration et établir un retour vérifié ; choisir les seuls GPU de calcul par leurs identifiants locaux ; conserver les autres périphériques et services ; attendre des horloges stables avant toute interrogation et relever fréquence, températures, puissance, ECC, VRAM utilisable et lien PCIe. Arrêter au premier défaut au lieu de forcer une réapplication de fréquence. Utiliser uniquement des procédures d'activation et de retour supportées par le pilote.

### 5. P2P : mesure historique distincte

Le test direct historique utilisait [l'outil de stress de lecture de NVDriver](https://github.com/nvdriver/nvdriver/blob/v0.5.0/tools/cuda_p2p_cyclic_read_stress.c). Vérifier que CUDA annonce l'accès réciproque sans modifier l'isolation du système. Si refusé, ne pas forcer : employer le trajet via RAM hôte ou une plateforme dont le P2P est pris en charge avec protections intactes. L'ancienne mesure dépendait d'une configuration de traduction DMA non retenue comme procédure reproductible sûre ; elle n'est pas attribuable au seul patch XBAR.

| Essai historique | Résultat |
|---|---:|
| Lecture/écriture croisée 4 Kio | 4/4 exactes |
| Lecture croisée 512 Kio | 8/8 réussies |
| Lecture distante de 8 Mio, 7 essais par direction | 9,828 et 9,800 Go/s, médianes |
| ECC relevé pendant ce test court | 0 corrigée / 0 non corrigée |

Le temps comprend lancement du noyau, lecture distante, transformation, écriture locale et synchronisation GPU, hors contrôle du résultat sur CPU. Ce n'est pas une mesure de débit duplex agrégé, ni une certification de stabilité longue, ni un gain d'inférence démontré. La validation distincte de calcul a vérifié 262 144 entiers par carte et deux motifs sur des allocations jusqu'à 4 Gio par carte, pas toute la VRAM.

Voir [METHODOLOGY.md](METHODOLOGY.md) et [ECC.md](ECC.md) pour les tests FMA/MMA et les limites. [BENCHMARKS.csv](BENCHMARKS.csv), [P2P.csv](P2P.csv) et `python3 recalculate.py` permettent de vérifier les calculs historiques.

## English summary

The experiment used two 32 GiB PCIe Tesla V100 (GV100/SM70). Upstream NVDriver v0.5.0, its release archive and recorded SHA-256, the local patch's exact SHA-256, and the two modified source paths are given above.

The local adaptation caps XBAR at 1,200 MHz, avoids increasing SYS or changing SYS/HUB dividers, verifies clock read-back and restores state on failure. Four GV100 kernel paths select the policy. Two dedicated tests verify thermal transitions, fallback and a dropped final clock write. No DMA/IOMMU, ECC or retired-page policy is patched. The patch dry-run passed against the untouched release files; the raw patch is not included, so a fully identical source rebuild cannot yet be claimed.

Use an isolated build VM without a GPU, the exact matching kernel and symbols, ABI 580, Rust 1.100.0, GCC 13.3.0 and upstream dependencies. The relative commands above reproduce the recorded build configuration after the source changes have been reviewed. The historical campaign recorded 5,656 passing Rust tests and 169 ignored, no failures, plus successful load/unload in a GPU-less VM. No new hardware run was performed for this guide. Preserve the upstream copyright and license in any redistributed derivative.

The historical final runtime profile targeted 1,425 MHz graphics clock and 1,053 MHz HBM2 following ECC incidents at 1,107 MHz. Per-device clock coefficients were 190 for the core and 78 for memory, global HBM override zero, automatic voltage. These historical settings are not safe universal values. Keep all ECC, retired-page, DMA isolation, cooling, thermal and power protections intact; do not reassert a clock reduced by a protection.

The historic short PCIe peer-read test achieved median 9.828 and 9.800 GB/s in opposite directions, seven 8 MiB reads each, with byte-for-byte result verification. Small read/write tests passed 4/4 and the 512 KiB cyclic-read test passed 8/8. The timed interval includes the kernel launch, remote load, transformation, local store, and GPU synchronization. CPU verification is excluded. No ECC errors were recorded during those short measurements. The original measurement depended on a DMA translation condition not provided here: do not weaken isolation. If CUDA does not advertise peer access, use host-staged transport or supported hardware/topology instead. No throughput guarantee follows from the XBAR patch.

References: [upstream release](https://github.com/nvdriver/nvdriver/releases/tag/v0.5.0), [upstream project](https://github.com/nvdriver/nvdriver), [peer-read stress source](https://github.com/nvdriver/nvdriver/blob/v0.5.0/tools/cuda_p2p_cyclic_read_stress.c).
