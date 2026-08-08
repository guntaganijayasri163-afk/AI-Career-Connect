/* ============================================
   AI Career Connect — Chat Interface Logic
   ============================================ */

document.addEventListener('DOMContentLoaded', function() {
    const chatMessages = document.getElementById('chatMessages');
    const chatInput = document.getElementById('chatInput');
    const sendBtn = document.getElementById('sendBtn');
    const newChatBtn = document.getElementById('newChatBtn');
    const chatList = document.getElementById('chatList');
    const chatTitle = document.getElementById('chatTitle');

    let currentConversationId = null;

    // --- Auto-resize Textarea ---
    if (chatInput) {
        chatInput.addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = (this.scrollHeight) + 'px';
        });

        chatInput.addEventListener('keydown', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });
    }

    if (sendBtn) {
        sendBtn.addEventListener('click', sendMessage);
    }

    // --- Suggestion Buttons ---
    document.querySelectorAll('.suggestion-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const text = this.getAttribute('data-message');
            if (text && chatInput) {
                chatInput.value = text;
                sendMessage();
            }
        });
    });

    // --- New Chat Button ---
    if (newChatBtn) {
        newChatBtn.addEventListener('click', createNewChat);
    }

    // --- Chat History Click Handlers ---
    if (chatList) {
        chatList.addEventListener('click', function(e) {
            const item = e.target.closest('.chat-list-item');
            const deleteBtn = e.target.closest('.chat-delete-btn');

            if (deleteBtn) {
                e.stopPropagation();
                const convId = deleteBtn.getAttribute('data-id');
                deleteChat(convId);
                return;
            }

            if (item) {
                const convId = item.getAttribute('data-id');
                loadChatHistory(convId);
            }
        });
    }

    // --- Send Message function ---
    async function sendMessage() {
        const message = chatInput.value.trim();
        if (!message) return;

        // Hide welcome banner if present
        const welcome = document.querySelector('.chat-welcome');
        if (welcome) welcome.style.display = 'none';

        // Append user message to UI
        appendMessage('user', message);
        chatInput.value = '';
        chatInput.style.height = 'auto';

        // Show typing indicator
        showTypingIndicator();

        try {
            const response = await fetch('/chat/send', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    message: message,
                    conversation_id: currentConversationId
                })
            });

            const data = await response.json();
            removeTypingIndicator();

            if (data.success) {
                currentConversationId = data.conversation_id;
                appendMessage('assistant', data.response);

                // Speak response if TTS is enabled
                if (window.isTTSEnabled && window.speakText) {
                    window.speakText(data.response);
                }
            } else {
                appendMessage('assistant', 'Error: ' + (data.error || 'Failed to send message'));
            }
        } catch (err) {
            removeTypingIndicator();
            appendMessage('assistant', 'Connection error. Please try again.');
        }
    }

    function appendMessage(role, content) {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message message-${role}`;

        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        avatar.innerHTML = role === 'user' ? '<i class="fas fa-user"></i>' : '<i class="fas fa-robot"></i>';

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.innerHTML = content.replace(/\n/g, '<br>');

        msgDiv.appendChild(avatar);
        msgDiv.appendChild(contentDiv);
        chatMessages.appendChild(msgDiv);

        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function showTypingIndicator() {
        const typingDiv = document.createElement('div');
        typingDiv.id = 'typingIndicator';
        typingDiv.className = 'message message-assistant';
        typingDiv.innerHTML = `
            <div class="message-avatar"><i class="fas fa-robot"></i></div>
            <div class="message-content typing-indicator">
                <span></span><span></span><span></span>
            </div>
        `;
        chatMessages.appendChild(typingDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function removeTypingIndicator() {
        const typing = document.getElementById('typingIndicator');
        if (typing) typing.remove();
    }

    async function createNewChat() {
        currentConversationId = null;
        chatMessages.innerHTML = `
            <div class="chat-welcome">
                <div class="welcome-icon"><i class="fas fa-robot"></i></div>
                <h3>Hello! I'm your AI Career Assistant</h3>
                <p>Ask me about career advice, job searching, skills development, or anything career-related!</p>
            </div>
        `;
        document.querySelectorAll('.chat-list-item').forEach(el => el.classList.remove('active'));
    }

    async function loadChatHistory(conversationId) {
        try {
            const res = await fetch(`/chat/history/${conversationId}`);
            const data = await res.json();

            if (data.success) {
                currentConversationId = data.conversation_id;
                chatMessages.innerHTML = '';

                data.messages.forEach(msg => {
                    appendMessage(msg.role, msg.content);
                });

                document.querySelectorAll('.chat-list-item').forEach(el => {
                    el.classList.toggle('active', el.getAttribute('data-id') == conversationId);
                });
            }
        } catch (err) {
            console.error('Failed to load history', err);
        }
    }

    async function deleteChat(conversationId) {
        if (!confirm('Are you sure you want to delete this conversation?')) return;

        try {
            const res = await fetch(`/chat/delete/${conversationId}`, { method: 'DELETE' });
            const data = await res.json();

            if (data.success) {
                const item = document.querySelector(`.chat-list-item[data-id="${conversationId}"]`);
                if (item) item.remove();
                if (currentConversationId == conversationId) createNewChat();
            }
        } catch (err) {
            console.error('Failed to delete chat', err);
        }
    }
});
