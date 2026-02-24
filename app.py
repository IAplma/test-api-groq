"""
Application web Flask pour l'interface de messagerie Groq avec design rétro 80s
"""
import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from groq import Groq

# Charger les variables d'environnement
load_dotenv()

app = Flask(__name__)

class GroqAPIClient:
    def __init__(self):
        """Initialiser le client Groq"""
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY non trouvée dans les variables d'environnement")

        self.client = Groq(api_key=api_key)
        self.model = "llama-3.1-8b-instant"  # Modèle par défaut

    def get_completion(self, prompt: str, max_tokens: int = 1024) -> str:
        """
        Obtenir une réponse de Groq

        Args:
            prompt: Le texte à envoyer à l'API
            max_tokens: Nombre maximum de tokens à générer

        Returns:
            La réponse textuelle de Groq
        """
        try:
            message = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                max_tokens=max_tokens,
                temperature=0.7,
            )
            return message.choices[0].message.content
        except Exception as e:
            return f"Erreur lors de l'appel API: {str(e)}"

    def get_information(self, topic: str) -> str:
        """
        Obtenir des informations sur un sujet

        Args:
            topic: Le sujet à rechercher

        Returns:
            Les informations trouvées
        """
        prompt = f"Donne-moi des informations précises et concises sur: {topic}"
        return self.get_completion(prompt)

    def ask_question(self, question: str) -> str:
        """
        Poser une question à Groq

        Args:
            question: La question à poser

        Returns:
            La réponse à la question
        """
        return self.get_completion(question)

# Initialiser le client Groq
groq_client = GroqAPIClient()

@app.route('/')
def index():
    """Page principale de l'interface de messagerie"""
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    """Endpoint pour poser une question"""
    data = request.get_json()
    question = data.get('question', '').strip()

    if not question:
        return jsonify({'error': 'Veuillez entrer une question'}), 400

    try:
        response = groq_client.ask_question(question)
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/info', methods=['POST'])
def info():
    """Endpoint pour obtenir des informations"""
    data = request.get_json()
    topic = data.get('topic', '').strip()

    if not topic:
        return jsonify({'error': 'Veuillez entrer un sujet'}), 400

    try:
        response = groq_client.get_information(topic)
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)