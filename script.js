// Language learning application
class LanguageLearningApp {
    constructor() {
        this.vocabulary = [];
        this.askedWords = new Set(); // Track asked words
        this.correctAnswers = 0;
        this.totalAttempts = 0;
        this.mainLanguage = 'polish';
        this.targetLanguage = 'english';
        this.translationDirection = 'to-main';
        this.currentWord = null;
        this.isLearning = false;
        this.vocabLoaded = false;
        this.autoNextTimeout = null;

        this.initializeEventListeners();
        this.disableStartButton();
        this.loadVocabulary();
    }

    async loadVocabulary() {
        try {
            const response = await fetch('english_multilingual_1000_words.json');
            const data = await response.json();
            this.vocabulary = data.english_multilingual_1000;
            this.vocabLoaded = true;
            this.enableStartButton();
            console.log('Vocabulary loaded:', this.vocabulary.length, 'words');
        } catch (error) {
            console.error('Error loading vocabulary:', error);
            // Fallback vocabulary for testing
            this.vocabulary = [
                {
                    english: 'hello',
                    polish: 'cześć',
                    german: 'hallo',
                    italian: 'ciao',
                    spanish: 'hola'
                },
                {
                    english: 'goodbye',
                    polish: 'do widzenia',
                    german: 'auf wiedersehen',
                    italian: 'arrivederci',
                    spanish: 'adiós'
                }
            ];
            this.vocabLoaded = true;
            this.enableStartButton();
        }
    }

    initializeEventListeners() {
        // Settings buttons
        document.getElementById('start-learning').addEventListener('click', () => this.startLearning());

        // Learning area buttons
        document.getElementById('check-answer').addEventListener('click', () => this.checkAnswer());
        document.getElementById('next-word').addEventListener('click', () => this.nextWord());
        document.getElementById('stop-session').addEventListener('click', () => this.showSessionStats());
        document.getElementById('back-to-settings').addEventListener('click', () => this.backToSettings());

        // Enter key support
        document.getElementById('answer-input').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.checkAnswer();
            }
        });
    }

    startLearning() {
        this.mainLanguage = document.getElementById('main-language').value;
        this.targetLanguage = document.getElementById('target-language').value;
        this.translationDirection = document.getElementById('translation-direction').value;

        // Validate settings
        if (this.mainLanguage === this.targetLanguage) {
            alert('Główny język i język docelowy muszą być różne!');
            return;
        }

        // Show learning area
        document.querySelector('.settings').style.display = 'none';
        document.getElementById('learning-area').style.display = 'block';

        // Reset session data
        this.askedWords.clear();
        this.correctAnswers = 0;
        this.totalAttempts = 0;
        this.isLearning = true;
        this.sessionStartTime = Date.now();
        this.updateProgress();

        // Start with first random word
        this.nextWord();
    }

    nextWord() {
        if (!this.isLearning || !this.vocabLoaded) {
            return;
        }

        // If we have used all words at least once, reset the set so we can repeat.
        if (this.askedWords.size >= this.vocabulary.length) {
            this.askedWords.clear();
        }

        // Choose a random word that hasn't been asked in this cycle yet
        let attempt = 0;
        const maxAttempts = 1000;
        let index;
        do {
            index = Math.floor(Math.random() * this.vocabulary.length);
            attempt++;
        } while (this.askedWords.has(index) && attempt < maxAttempts);

        this.askedWords.add(index);
        this.currentWord = this.vocabulary[index];

        // Update UI
        document.getElementById('feedback').style.display = 'none';
        document.getElementById('answer-input').value = '';
        document.getElementById('answer-input').focus();

        this.displayWord();
        this.updateProgress();
    }

    displayWord() {
        const wordElement = document.getElementById('word-to-translate');
        const instructionElement = document.getElementById('instruction');

        if (this.translationDirection === 'to-main') {
            // Translate FROM target language TO main language
            wordElement.textContent = this.currentWord[this.targetLanguage];
            instructionElement.textContent = `Przetłumacz na język ${this.getLanguageName(this.mainLanguage)}`;
        } else {
            // Translate FROM main language TO target language
            wordElement.textContent = this.currentWord[this.mainLanguage];
            instructionElement.textContent = `Przetłumacz na język ${this.getLanguageName(this.targetLanguage)}`;
        }
    }

    checkAnswer() {
        const userAnswer = document.getElementById('answer-input').value.trim().toLowerCase();
        const feedbackElement = document.getElementById('feedback');
        const feedbackText = document.getElementById('feedback-text');

        let correctAnswer;
        if (this.translationDirection === 'to-main') {
            correctAnswer = this.currentWord[this.mainLanguage].toLowerCase();
        } else {
            correctAnswer = this.currentWord[this.targetLanguage].toLowerCase();
        }

        this.totalAttempts++;

        if (userAnswer === correctAnswer) {
            this.correctAnswers++;
            feedbackElement.className = 'feedback correct';
            feedbackText.textContent = `Poprawnie! "${this.currentWord[this.targetLanguage]}" = "${this.currentWord[this.mainLanguage]}"`;
        } else {
            feedbackElement.className = 'feedback incorrect';
            feedbackText.textContent = `Niepoprawnie. Poprawna odpowiedź: "${correctAnswer}"`;
        }

        feedbackElement.style.display = 'block';

        // Automatically proceed to the next word after a short pause
        clearTimeout(this.autoNextTimeout);
        this.autoNextTimeout = setTimeout(() => {
            if (this.isLearning) {
                this.nextWord();
            }
        }, 1400);
    }

    updateProgress() {
        const asked = this.askedWords.size;
        const total = this.vocabulary.length;
        const progress = total === 0 ? 0 : (asked / total) * 100;
        const accuracy = this.totalAttempts === 0 ? 0 : (this.correctAnswers / this.totalAttempts) * 100;

        document.getElementById('progress-fill').style.width = `${progress}%`;
        document.getElementById('progress-text').textContent = `Ukończono: ${asked}/${total} słów | Dokładność: ${accuracy.toFixed(1)}%`;
    }

    showCompletion() {
        // This function is no longer used in continuous learning mode
        // But kept for compatibility
        this.showSessionStats();
    }

    showSessionStats() {
        const accuracy = this.totalAttempts > 0 ? (this.correctAnswers / this.totalAttempts * 100) : 0;
        const card = document.querySelector('.card');
        card.innerHTML = `
            <div class="word-display">
                <h2>Statystyki Sesji</h2>
                <div class="stats">
                    <p><strong>Poprawnych odpowiedzi:</strong> ${this.correctAnswers}/${this.totalAttempts} (${accuracy.toFixed(1)}%)</p>
                    <p><strong>Unikalnych słów:</strong> ${this.askedWords.size}/1000</p>
                    <p><strong>Czas nauki:</strong> ${Math.floor((Date.now() - this.sessionStartTime) / 1000 / 60)} minut</p>
                </div>
            </div>
            <div class="controls">
                <button id="continue-learning" class="btn-primary">Kontynuuj Naukę</button>
                <button id="stop-learning" class="btn-secondary">Zatrzymaj Naukę</button>
                <button id="back-to-settings-stats" class="btn-secondary">Zmień Ustawienia</button>
            </div>
        `;

        document.getElementById('continue-learning').addEventListener('click', () => {
            this.nextWord();
        });

        document.getElementById('stop-learning').addEventListener('click', () => {
            this.isLearning = false;
            clearTimeout(this.autoNextTimeout);
            this.backToSettings();
        });

        document.getElementById('back-to-settings-stats').addEventListener('click', () => {
            this.backToSettings();
        });
    }

    backToSettings() {
        this.isLearning = false;
        clearTimeout(this.autoNextTimeout);
        document.querySelector('.settings').style.display = 'block';
        document.getElementById('learning-area').style.display = 'none';
    }

    enableStartButton() {
        const button = document.getElementById('start-learning');
        if (button) {
            button.disabled = false;
            button.textContent = 'Rozpocznij Naukę';
        }
    }

    disableStartButton() {
        const button = document.getElementById('start-learning');
        if (button) {
            button.disabled = true;
            button.textContent = 'Ładowanie słówek…';
        }
    }

    getLanguageName(code) {
        const names = {
            polish: 'polski',
            english: 'angielski',
            german: 'niemiecki',
            italian: 'włoski',
            spanish: 'hiszpański'
        };
        return names[code] || code;
    }
}

// Initialize the application when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new LanguageLearningApp();
});