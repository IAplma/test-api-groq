// Script pour l'interface de messagerie GROQ TERMINAL
document.addEventListener('DOMContentLoaded', function() {
    const chatWindow = document.getElementById('chat-window');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const inputLabel = document.getElementById('input-label');
    const modeBtns = document.querySelectorAll('.mode-btn');

    let currentMode = 'question';

    // Gestionnaire de changement de mode
    modeBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            modeBtns.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            currentMode = this.dataset.mode;
            updateInputLabel();
        });
    });

    // Mise à jour du label d'entrée
    function updateInputLabel() {
        if (currentMode === 'question') {
            inputLabel.textContent = 'QUESTION >';
        } else {
            inputLabel.textContent = 'SUJET >';
        }
    }

    // Fonction pour ajouter un message au chat
    function addMessage(type, content, timestamp = null) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type}-message`;

        const timestampSpan = document.createElement('span');
        timestampSpan.className = 'timestamp';
        timestampSpan.textContent = timestamp || getCurrentTime();

        const contentSpan = document.createElement('span');
        contentSpan.className = 'content';
        contentSpan.textContent = content;

        messageDiv.appendChild(timestampSpan);
        messageDiv.appendChild(contentSpan);

        chatWindow.appendChild(messageDiv);
        chatWindow.scrollTop = chatWindow.scrollHeight;
    }

    // Fonction pour obtenir l'heure actuelle au format 80s
    function getCurrentTime() {
        const now = new Date();
        const hours = String(now.getHours()).padStart(2, '0');
        const minutes = String(now.getMinutes()).padStart(2, '0');
        const seconds = String(now.getSeconds()).padStart(2, '0');
        return `[${hours}:${minutes}:${seconds}]`;
    }

    // Fonction pour envoyer un message
    async function sendMessage() {
        const message = userInput.value.trim();
        if (!message) return;

        // Désactiver l'entrée pendant le traitement
        userInput.disabled = true;
        sendBtn.disabled = true;
        sendBtn.textContent = 'ENVOI...';

        // Ajouter le message utilisateur
        addMessage('user', message);

        // Ajouter un indicateur de chargement
        const loadingDiv = document.createElement('div');
        loadingDiv.className = 'message bot-message';
        loadingDiv.innerHTML = `
            <span class="timestamp">${getCurrentTime()}</span>
            <span class="content">Traitement en cours<span class="loading">█</span></span>
        `;
        chatWindow.appendChild(loadingDiv);
        chatWindow.scrollTop = chatWindow.scrollHeight;

        try {
            // Envoyer la requête au serveur
            const endpoint = currentMode === 'question' ? '/ask' : '/info';
            const payload = currentMode === 'question'
                ? { question: message }
                : { topic: message };

            const response = await fetch(endpoint, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(payload)
            });

            const data = await response.json();

            // Supprimer l'indicateur de chargement
            chatWindow.removeChild(loadingDiv);

            if (response.ok) {
                addMessage('bot', data.response);
            } else {
                addMessage('system', `ERREUR: ${data.error}`);
            }

        } catch (error) {
            // Supprimer l'indicateur de chargement
            chatWindow.removeChild(loadingDiv);
            addMessage('system', `ERREUR: Impossible de contacter le serveur - ${error.message}`);
        }

        // Réactiver l'entrée
        userInput.disabled = false;
        sendBtn.disabled = false;
        sendBtn.textContent = 'ENVOYER';
        userInput.value = '';
        userInput.focus();
    }

    // Gestionnaire d'événement pour le bouton envoyer
    sendBtn.addEventListener('click', sendMessage);

    // Gestionnaire d'événement pour la touche Entrée
    userInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter' && !sendBtn.disabled) {
            sendMessage();
        }
    });

    // Focus initial sur l'entrée
    userInput.focus();

    // Animation de blink pour le curseur (effet rétro)
    setInterval(() => {
        const cursor = document.querySelector('.loading');
        if (cursor) {
            cursor.style.visibility = cursor.style.visibility === 'hidden' ? 'visible' : 'hidden';
        }
    }, 500);
});