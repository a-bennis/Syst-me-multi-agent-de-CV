# 🤖 Multi-Agent CV Analyzer

Un projet d'analyse automatisée de CV basé sur une architecture **multi-agent** utilisant **Agno** et **Mistral AI**.  
Chaque agent a un rôle spécifique dans la chaîne de raisonnement RH, depuis le chargement des données jusqu’à la recommandation finale du profil.

---

## 🧠 Objectif

Analyser plusieurs profils de candidats à partir d’un fichier CSV (`candidates.csv`) et produire automatiquement pour chacun :

- 🧩 **Compétences techniques** et **soft skills**  
- 💬 **Résumé RH professionnel**  
- 🎯 **Recommandation de poste** avec score d’adéquation  

---

## ⚙️ Architecture des agents

| Agent | Rôle | Description |
|--------|------|-------------|
| 🧩 **Data Loader Agent** | Prépare les CV | Lit les données brutes depuis le fichier CSV |
| 🧠 **Skills Extractor Agent** | Extrait les compétences | Identifie les hard skills et soft skills |
| 💬 **HR Summary Agent** | Résume le profil | Produit un résumé clair et professionnel |
| 🎯 **Recommendation Agent** | Donne la recommandation | Détermine le poste idéal et un score d’adéquation |

---

![Exemple d’exécution du système](image.png)
![Exemple d’exécution du système](image2.png)

