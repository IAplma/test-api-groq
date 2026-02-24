# test-api-groq

Client Python pour appeler l'API Groq et obtenir des informations via l'IA avec une interface web rétro 80s.

## Installation

1. Cloner le repository
2. Créer un environnement virtuel:
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

3. Installer les dépendances:
```bash
pip install -r requirements.txt
```

4. Créer un fichier `.env` à partir du template:
```bash
cp .env.example .env
```

5. Ajouter votre clé API Groq dans le fichier `.env`:
```
GROQ_API_KEY=votre_cle_api_groq_ici
```

## Utilisation

### Interface Web Rétro 80s (Recommandé)

Lancez l'application web avec design rétro années 80 :

```bash
python app.py
```

Puis ouvrez votre navigateur à l'adresse : http://localhost:5000

L'interface propose deux modes :
- **QUESTION** : Posez des questions directes à l'IA
- **INFO** : Obtenez des informations détaillées sur un sujet

### Script en Ligne de Commande

```bash
python main.py
```

### Utiliser le client dans votre code
```python
from main import GroqAPIClient

client = GroqAPIClient()

# Poser une question
response = client.ask_question("Qu'est-ce que Python?")
print(response)

# Obtenir des informations
info = client.get_information("histoire de l'informatique")
print(info)

# Envoi d'un prompt personnalisé
result = client.get_completion("Explique-moi les algorithmes de tri")
print(result)
```

## Fonctionnalités

- `get_completion(prompt)`: Envoyer un prompt personnalisé
- `ask_question(question)`: Poser une question
- `get_information(topic)`: Obtenir des informations sur un sujet
- Interface web rétro 80s avec effets CRT et couleurs néon

## Configuration

Modèles disponibles:
- `llama-3.1-8b-instant` (par défaut)
- Autres modèles Groq selon votre compte

Vous pouvez changer le modèle en modifiant `self.model` dans la classe `GroqAPIClient`.

## Design Rétro 80s

L'interface web présente un design inspiré des années 80 avec :
- Couleurs néon (rose, bleu, vert, jaune)
- Effets CRT (lignes de balayage)
- Police pixelisée "Press Start 2P"
- Bordures épaisses et ombres lumineuses
- Animations de blink et glow

## Obtenir une clé API

Visitez: https://console.groq.com/keys