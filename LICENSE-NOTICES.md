# Provenance des projets et licences

- [NVDriver v0.5.0](https://github.com/nvdriver/nvdriver/releases/tag/v0.5.0), projet amont. Le fichier LICENSE de l'archive locale est sous licence MIT, copyright 2026 QuixiAI / Eric Hartford. Les auteurs et le projet amont doivent être crédités. Laurent est à l’origine du projet d’adaptation locale, avec développement assisté par IA ; le pilote amont reste crédité à ses auteurs.
- [Sonde de calcul](https://github.com/nvdriver/nvdriver/blob/v0.5.0/src/tools/nvdriver-tune/src/bench.rs) et [sonde CUDA de lecture croisée](https://github.com/nvdriver/nvdriver/blob/v0.5.0/tools/cuda_p2p_cyclic_read_stress.c) : sources amont utilisées pour les tests ; aucune copie de leur code ici.
- Linux et ses pilotes, CUDA, NVIDIA et les autres composants sont des projets de tiers, régis par leurs licences respectives. Aucune licence globale du présent dossier ne s'applique à ces composants.

### Attribution et publication

Le contenu du dossier (texte, synthèses, script de statistiques) a été préparé avec l'aide d'agents IA. Il ne contient pas de code du pilote, composants binaires, correctifs locaux ni données brutes. Aucune licence de redistribution générale n’est accordée pour les fichiers originaux de ce dossier. Si un correctif est ajouté ultérieurement : figer la source et le commit, préserver les notices MIT, documenter la contribution locale et vérifier le droit de redistribution de chaque fichier et de ses dépendances.
