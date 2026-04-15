/**
 * Medical Chatbot - Chat Functionality
 * Handles UI interactions and API communication
 */

// DOM Elements
const welcomeSection = document.getElementById('welcomeSection');
const chatSection = document.getElementById('chatSection');
const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const typingIndicator = document.getElementById('typingIndicator');

// Chat state
let isProcessing = false;

/**
 * Start chat - transition from welcome to chat interface
 */
function startChat() {
    welcomeSection.style.display = 'none';
    chatSection.style.display = 'block';
    messageInput.focus();
}

/**
 * Back to welcome screen
 */
function backToWelcome() {
    if (confirm('Are you sure you want to end this conversation?')) {
        chatSection.style.display = 'none';
        welcomeSection.style.display = 'block';
        // Optionally clear chat history
        // clearChatHistory();
    }
}

/**
 * Handle keyboard shortcuts
 */
function handleKeyPress(event) {
    // Enter without Shift = Send message
    if (event.key === 'Enter' && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
}

/**
 * Auto-resize textarea as user types
 */
messageInput.addEventListener('input', function() {
    this.style.height = 'auto';
    this.style.height = (this.scrollHeight) + 'px';
});

/**
 * Send user message to chatbot
 */
async function sendMessage() {
    const question = messageInput.value.trim();

    // Validate input
    if (!question || isProcessing) {
        return;
    }

    // Disable input during processing
    isProcessing = true;
    sendBtn.disabled = true;
    messageInput.disabled = true;

    // Add user message to chat
    addMessage(question, 'user');

    // Clear input
    messageInput.value = '';
    messageInput.style.height = 'auto';

    // Show typing indicator
    showTypingIndicator();

    try {
        // Send to backend API
        const response = await fetch('/ask', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ question: question })
        });

        const data = await response.json();

        // Hide typing indicator
        hideTypingIndicator();

        if (data.success) {
            // Add bot response
            addMessage(data.answer, 'bot');

            // Optionally show sources
            if (data.sources && data.sources.length > 0) {
                addSourcesMessage(data.sources);
            }
        } else {
            // Show error message
            addMessage(
                data.answer || 'Sorry, I encountered an error. Please try again.',
                'bot',
                true
            );
        }

    } catch (error) {
        hideTypingIndicator();
        addMessage(
            'Sorry, I\'m having trouble connecting. Please check your internet connection and try again.',
            'bot',
            true
        );
        console.error('Error:', error);
    } finally {
        // Re-enable input
        isProcessing = false;
        sendBtn.disabled = false;
        messageInput.disabled = false;
        messageInput.focus();
    }
}

/**
 * Ask a predefined question (from suggestion chips)
 */
function askQuestion(question) {
    messageInput.value = question;
    sendMessage();
}

/**
 * Add message to chat interface
 */
function addMessage(text, sender, isError = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;

    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.innerHTML = sender === 'user'
        ? '<i class="fas fa-user"></i>'
        : '<i class="fas fa-robot"></i>';

    const content = document.createElement('div');
    content.className = 'message-content';

    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';
    if (isError) {
        bubble.style.background = '#FEE2E2';
        bubble.style.color = '#991B1B';
    }
    bubble.textContent = text;

    const time = document.createElement('div');
    time.className = 'message-time';
    time.textContent = getCurrentTime();

    content.appendChild(bubble);
    content.appendChild(time);

    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);

    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

/**
 * Add sources information to chat
 */
function addSourcesMessage(sources) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message bot-message';

    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.innerHTML = '<i class="fas fa-book-medical"></i>';

    const content = document.createElement('div');
    content.className = 'message-content';

    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';
    bubble.style.background = '#F3F4F6';
    bubble.style.fontSize = '0.875rem';

    let sourcesHTML = '<strong><i class="fas fa-info-circle"></i> Sources:</strong><br><br>';
    sources.forEach((source, index) => {
        sourcesHTML += `<div style="margin-bottom: 8px;">
            <strong>${index + 1}.</strong> ${source.content}<br>
            <em style="color: #6B7280; font-size: 0.75rem;">From: ${source.source}</em>
        </div>`;
    });

    bubble.innerHTML = sourcesHTML;
    content.appendChild(bubble);

    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);

    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

/**
 * Show typing indicator
 */
function showTypingIndicator() {
    typingIndicator.style.display = 'flex';
    scrollToBottom();
}

/**
 * Hide typing indicator
 */
function hideTypingIndicator() {
    typingIndicator.style.display = 'none';
}

/**
 * Scroll chat to bottom
 */
function scrollToBottom() {
    setTimeout(() => {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }, 100);
}

/**
 * Get current time formatted
 */
function getCurrentTime() {
    const now = new Date();
    let hours = now.getHours();
    let minutes = now.getMinutes();
    const ampm = hours >= 12 ? 'PM' : 'AM';

    hours = hours % 12;
    hours = hours ? hours : 12;
    minutes = minutes < 10 ? '0' + minutes : minutes;

    return `${hours}:${minutes} ${ampm}`;
}

/**
 * Clear chat history (optional)
 */
function clearChatHistory() {
    // Keep only the initial bot greeting
    const initialMessage = chatMessages.querySelector('.message');
    chatMessages.innerHTML = '';
    chatMessages.appendChild(initialMessage);
}

/**
 * Check if chatbot is online
 */
async function checkHealth() {
    try {
        const response = await fetch('/health');
        const data = await response.json();
        console.log('Chatbot status:', data);
    } catch (error) {
        console.error('Health check failed:', error);
    }
}

// Run health check on load
window.addEventListener('load', () => {
    checkHealth();
});

// Focus input when chat section is visible
const observer = new MutationObserver((mutations) => {
    mutations.forEach((mutation) => {
        if (mutation.target.style.display === 'block' && mutation.target === chatSection) {
            messageInput.focus();
        }
    });
});

observer.observe(chatSection, { attributes: true, attributeFilter: ['style'] });
