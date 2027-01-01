# Protocole et étapes de validation

## Matériel et compilation

Lenovo ThinkStation P910 sous Ubuntu ; deux cartes Tesla V100 PCIe, GV100/Volta SM70, 32 Gio chacune, ECC actif ; deux liens PCIe 3.0 ×16 sur le premier processeur. Driver NVDriver 0.5.0 adapté localement, noyau de compilation 7.0.0-44-generic / ABI 580 selon le bilan d'installation. Le matériel d'affichage et les autres GPU restent hors périmètre.

La compilation du module utilise l'archive de version amont et une adaptation locale préservant la limite XBAR à 1 200 MHz. Le pilote conserve la gestion automatique des tensions. Le test logiciel a compté 5 656 réussites, 169 ignorés, aucun échec ; un chargement/retrait du module dans une VM sans GPU a validé sa compatibilité avec le noyau, et non le fonctionnement des V100. Les tables de symboles ont été contrôlées. La simulation de retour arrière a réussi.

## Campagne de microbenchmarks (30 décembre)

Référence à 1 290 MHz et candidat à 1 425 MHz, **tous deux avec HBM à 1 107 MHz**. Les deux GPU travaillent simultanément. Médianes des durées par lancement d'événements CUDA. Les paliers intermédiaires sont 1 350 et 1 380 MHz. Deux campagnes à 1 425 MHz ont duré environ 24 et 75 s, avec contrôles suspendant ponctuellement le calcul.

- FMA : sonde fondée sur le projet amont ; chaque résultat et sa signature comparés à une référence CPU indépendante.
- MMA : blocs de calcul Tensor Cores FP16, accumulations FP32, alternance des signes et vérification de chaque résultat exact.
- 29 412 lancements chronométrés et 24 séries hors échauffements ; gain calculé par durée de référence / durée candidate − 1. Les durées arrondies du CSV donnent des résultats proches des calculs d'origine.
- Max GPU 56/57 °C ; HBM 51/54 °C ; plus fortes puissances moyennes relevées 152,8/145,9 W ; aucune nouvelle erreur ECC relevée, aucune nouvelle alerte PCIe ou Xid repérée dans les journaux surveillés. Les capteurs sont échantillonnés.

## Campagne P2P indépendante (30 décembre)

Avant la campagne, les requêtes CUDA d'accès direct entre cartes étaient refusées. Pendant le test elles ont été autorisées, puis refusées à nouveau après la restauration des protections initiales. Les deux cartes ont lu et écrit directement dans la mémoire de l'autre. Aucun changement global de démarrage n'a été appliqué pour ce test initial.

- 4 tests lecture/écriture croisés de 4 Kio réussis sur 4 ; 8 passages croisés de 512 Kio réussis sur 8 ;
- 7 lectures de 8 Mio chronométrées par sens, médianes de 9,828 et 9,800 Go/s (décimal). Le noyau lit un tampon distant, transforme le résultat et écrit en mémoire locale ; la mesure inclut ces opérations et la synchronisation. Lecture de validation CPU hors chronométrage. La recette de mesure contient 14 résultats valides et des durées reconstituées à partir des débits arrondis.
- ECC relevé à zéro pendant le test court. Aucune conclusion de stabilité longue.

L'accès P2P sur cette combinaison système/pilote dépend de l'architecture PCIe et des paramètres d'isolation DMA. La campagne historique a comporté une réduction temporaire de l'isolation strictement limitée aux GPU de calcul. Une telle réduction peut permettre à un périphérique de lire/écrire des zones de mémoire système auxquelles il n'avait pas accès auparavant : elle ne doit pas être reproduite sur une machine sensible, multi-utilisateur ou sans audit explicite. Ce compte rendu ne contient pas de commandes pour la réaliser.

## Profil du 31 décembre

Après des incidents à 1 107 MHz, un profil NVDriver 0.5.0 seul est sélectionné : fréquence cible GPU 1 425 MHz et HBM 1 053 MHz pour les deux cartes. ECC, ventilation, repli automatique de fréquence et seuils thermiques sont conservés. Le service doit échouer en sécurité au lieu de choisir silencieusement une ancienne version. Deux relevés du profil sont cohérents, la capacité CUDA réciproque est vérifiée. Le 1er janvier, une campagne Nano 95B a ensuite fonctionné sous ce profil sans ECC relevée sur la durée courte (voir rapport ECC). Il ne s'agit pas d'une nouvelle mesure des noyaux FMA/MMA sous le profil 1 053 MHz. 

## Reproduction et retour

Comparer uniquement les cartes et protocoles compatibles, à charge identique, en gardant ECC actif et la tension automatique. Mesurer la fréquence réellement appliquée, les températures GPU/HBM, la consommation, les compteurs ECC avant/après, les Xid et la VRAM. Arrêter au premier défaut au lieu de réimposer une fréquence. Conserver un profil connu et testé, et vérifier le retour par capteurs après redémarrage autorisé. Aucun nouveau test matériel n'a été lancé pour préparer cette publication. Toute nouvelle campagne de mémoire serait soumise à une décision explicite et séparée.
