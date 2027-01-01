# Limites et statut de publication

- Aucun record, certification de stabilité ni affiliation officielle NVIDIA/QuixiAI n'est revendiqué.
- Les 5 656 tests Rust ne sont pas 5 656 essais physiques sur le P910. Le test VM a lieu sans GPU.
- Les 29 412 lancements concernent des noyaux courts et des paliers de fréquence ; ils ne couvrent pas les 64 Gio de VRAM ni des missions de plusieurs heures.
- Les gains FMA/MMA du 30/12 ont été observés à 1 107 MHz HBM et ne peuvent pas être attribués au profil final 1 053 MHz. Le 1 425 MHz est une cible, non une fréquence constante sur toutes les charges.
- Le P2P mesure une lecture avec transformation et synchronisation, pas le débit PCIe maximal, ni une bande passante bidirectionnelle cumulée. Le test initial a été restauré et ne démontre pas à lui seul un démarrage à froid reproductible.
- ECC à zéro pendant une campagne et remise à zéro de compteur ne garantissent pas la fiabilité matérielle. L'incident du GPU 1 reste non localisé.
- La réduction de l'isolation DMA est une question de sécurité distincte de la performance. Aucune instruction mécanique de contournement n'est fournie.
- Les sources brutes et le module compilé ne sont pas inclus ; le calcul des gains peut être reproduit, mais pas la construction indépendante du pilote à partir de ce dossier.
