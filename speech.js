/* ============================================
   AI Career Connect — Speech & Voice Integration
   ============================================ */

window.isTTSEnabled = false;

document.addEventListener('DOMContentLoaded', function() {
    const voiceInputBtn = document.getElementById('voiceInputBtn');
    const ttsToggleBtn = document.getElementById('ttsToggleBtn');
    const chatInput = document.getElementById('chatInput');
    const recordingStatus = document.getElementById('recordingStatus');

    // --- Web Speech API (Speech Recognition) ---
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

    if (SpeechRecognition && voiceInputBtn) {
        const recognition = new SpeechRecognition();
        recognition.continuous = false;
        recognition.interimResults = false;
        recognition.lang = 'en-US';

        let isListening = false;

        voiceInputBtn.addEventListener('click', function() {
            if (isListening) {
                recognition.stop();
            } else {
                recognition.start();
            }
        });

        recognition.onstart = function() {
            isListening = true;
            voiceInputBtn.classList.add('active');
            if (recordingStatus) recordingStatus.classList.remove('hidden');
        };

        recognition.onend = function() {
            isListening = false;
            voiceInputBtn.classList.remove('active');
            if (recordingStatus) recordingStatus.classList.add('hidden');
        };

        recognition.onresult = function(event) {
            const transcript = event.results[0][0].transcript;
            if (chatInput) {
                chatInput.value = (chatInput.value ? chatInput.value + ' ' : '') + transcript;
                chatInput.dispatchEvent(new Event('input'));
            }
        };

        recognition.onerror = function(event) {
            console.error('Speech recognition error:', event.error);
            recognition.stop();
        };
    } else if (voiceInputBtn) {
        voiceInputBtn.title = 'Speech Recognition not supported in this browser';
        voiceInputBtn.disabled = true;
    }

    // --- Text-to-Speech Toggle ---
    if (ttsToggleBtn) {
        ttsToggleBtn.addEventListener('click', function() {
            window.isTTSEnabled = !window.isTTSEnabled;
            this.classList.toggle('active', window.isTTSEnabled);
            this.title = window.isTTSEnabled ? 'Text-to-Speech: ON' : 'Text-to-Speech: OFF';
        });
    }

    // --- Global Speech Function ---
    window.speakText = function(text) {
        if ('speechSynthesis' in window) {
            window.speechSynthesis.cancel(); // Stop ongoing speech
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.rate = 1.0;
            utterance.pitch = 1.0;
            window.speechSynthesis.speak(utterance);
        }
    };
});
