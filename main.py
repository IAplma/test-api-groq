"""
Script principal pour appeler l'API Groq
"""
import os
from dotenv import load_dotenv
from groq import Groq

# Charger les variables d'environnement
load_dotenv()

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


def main():
    """Fonction principale"""
    try:
        # Initialiser le client
        groq_client = GroqAPIClient()
        print("✓ Connexion à l'API Groq réussie\n")
        
        # Boucle interactive
        while True:
            print("\n--- Menu ---")
            print("1. Poser une question")
            print("2. Obtenir des informations sur un sujet")
            print("3. Quitter")
            
            choice = input("\nChoisissez une option (1/2/3): ").strip()
            
            if choice == "1":
                question = input("Posez votre question: ").strip()
                if question:
                    print("\n⏳ Traitement en cours...")
                    response = groq_client.ask_question(question)
                    print(f"\n✓ Réponse:\n{response}")
                else:
                    print("❌ Veuillez entrer une question.")
            
            elif choice == "2":
                topic = input("Entrez le sujet: ").strip()
                if topic:
                    print("\n⏳ Traitement en cours...")
                    response = groq_client.get_information(topic)
                    print(f"\n✓ Informations:\n{response}")
                else:
                    print("❌ Veuillez entrer un sujet.")
            
            elif choice == "3":
                print("\n👋 Au revoir!")
                break
            
            else:
                print("❌ Option invalide. Veuillez choisir 1, 2 ou 3.")
        
    except ValueError as e:
        print(f"Erreur de configuration: {e}")
        print("\nAssurez-vous que la clé API est configurée dans le fichier .env")


if __name__ == "__main__":
    main()
