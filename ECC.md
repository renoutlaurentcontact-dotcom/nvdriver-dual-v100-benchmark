# Incidents ECC : traces et décisions

La campagne historique a rencontré trois Xid 48, erreurs ECC double bit non corrigibles sur la première V100 (partition HBM2 6, sous-partition 0). Les relevés totalisent 2 341 échantillons ; aucun dépassement VRAM mesuré. Les adresses des défauts récents ne sont pas connues.

| Incident | VRAM GPU1/GPU2 (Gio) | Températures GPU1/HBM1 (°C) | Augmentation compteur ECC double bit |
|---|---:|---:|---:|
| 30 déc. 2026, épisode 1 | 28,19 / 27,65 | 67 / 72 | 860 |
| 30 déc. 2026, épisode 2 | 28,19 / 27,65 | 66 / 73 | 40 |
| 31 déc. 2026, épisode 3 | 29,68 / 28,63 | 65 / 69 | 53 |

Les deux premiers incidents ont eu lieu sans prédiction MTP-3, le troisième avec MTP-3 ; tous à 1 107 MHz HBM. Le nombre d'erreurs n'est pas le nombre de cellules ou pages distinctes endommagées. La fréquence constructeur documentée pour une V100 PCIe 32 Go est de l'ordre de 877 MHz ; 1 053 MHz reste au-dessus de cette référence. Une récidive reste possible.

Le relevé historique des pages exclues indiquait 1 et 9 entrées sur les deux cartes ; ne pas en déduire une capacité totale défectueuse. La granularité de l'allocateur local et celle du pilote officiel ne sont pas nécessairement identiques. Une baisse de fréquence, un redémarrage ou une remise à zéro des compteurs n'est pas une réparation matérielle.

## Profil abaissé et preuve en inférence

Après un signal simple bit et un repli automatique HBM, le 31/12 a été retenu un profil cible 1 425/1 053 MHz sur chaque V100. Sur la campagne d'endurance courte Nano 95B du 01/01 : 436,344 s, 26/26 demandes et 76 assertions ; aucun ECC observé aux relevés ; pics GPU 74/61 °C, HBM 73/62 °C. VRAM maximale 29 305/31 187 Mio, réserve minimale 3 187/1 305 Mio. Puissance maximale échantillonnée 259,892/186,65 W, donc le plafond nominal de 250 W n'a pas été respecté à chaque échantillon de la première carte. L'horloge GPC a varié de 1 350 à 1 425 MHz sur la première carte, la seconde est restée à 1 425 MHz. HBM à 1 053 MHz. Ce test n'établit ni stabilité à plusieurs heures ni disparition du défaut.

## Références techniques

- [Diagnostic Xid NVIDIA](https://docs.nvidia.com/deploy/gpu-debug-guidelines/620/gpu-node-triage.html)
- [Dynamic Page Retirement FAQ NVIDIA](https://docs.nvidia.com/deploy/dynamic-page-retirement/latest/faq.html)
- [Tesla V100 PCIe Product Brief](https://images.nvidia.com/content/tesla/pdf/Tesla-V100-PCIe-Product-Brief.pdf)
- [Paramètres NVDriver 0.5.0](https://github.com/nvdriver/nvdriver/blob/v0.5.0/docs/MODULE_PARAMETERS.md)

Les références n'approuvent pas notre réglage local. Elles décrivent les mécanismes du matériel et les limites à considérer.
