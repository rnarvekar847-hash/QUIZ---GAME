'use strict';

// The question data and scoring rules are based on the Python Quiz Game.
const QUESTIONS = [
  {
    question: 'Which programming language are we using to build this game?',
    options: { A: 'Java', B: 'Python', C: 'C++', D: 'JavaScript' },
    answer: 'B'
  },
  {
    question: 'What is the brain of a computer called?',
    options: { A: 'RAM', B: 'CPU', C: 'Hard Drive', D: 'Motherboard' },
    answer: 'B'
  },
  {
    question: 'What does HTML stand for?',
    options: {
      A: 'Hyper Text Markup Language',
      B: 'High Text Markup Language',
      C: 'Hyper Text Market Language',
      D: 'High Text Market Language'
    },
    answer: 'A'
  },
  {
    question: 'What is the full form of CSS?',
    options: {
      A: 'Cascading Style Sheets',
      B: 'Computer Style Sheets',
      C: 'Creative Style Sheets',
      D: 'Colorful Style Sheets'
    },
    answer: 'A'
  },
  {
    question: 'What is the full form of SQL?',
    options: {
      A: 'Structured Query Language',
      B: 'Stylish Question Language',
      C: 'Stylesheet Query Language',
      D: 'Statement Question Language'
    },
    answer: 'A'
  }
];

const CORRECT_POINTS = 10;
const WRONG_POINTS = 5;
const LETTERS = ['A', 'B', 'C', 'D'];

const elements = {
  welcome: document.querySelector('#welcome-screen'),
  quiz: document.querySelector('#quiz-screen'),
  result: document.querySelector('#result-screen'),
  startForm: document.querySelector('#start-form'),
  playerNameInput: document.querySelector('#player-name'),
  nameError: document.querySelector('#name-error'),
  rulesToggle: document.querySelector('#rules-toggle'),
  rulesPanel: document.querySelector('#rules-panel'),
  quizPlayerName: document.querySelector('#quiz-player-name'),
  liveScore: document.querySelector('#live-score'),
  questionCounter: document.querySelector('#question-counter'),
  progressPercent: document.querySelector('#progress-percent'),
  progressBar: document.querySelector('#progress-bar'),
  progressFill: document.querySelector('#progress-fill'),
  questionTitle: document.querySelector('#question-title'),
  answerList: document.querySelector('#answer-list'),
  feedback: document.querySelector('#feedback'),
  nextButton: document.querySelector('#next-button'),
  resultPlayerName: document.querySelector('#result-player-name'),
  finalScore: document.querySelector('#final-score'),
  correctCount: document.querySelector('#correct-count'),
  wrongCount: document.querySelector('#wrong-count'),
  accuracyValue: document.querySelector('#accuracy-value'),
  resultMessage: document.querySelector('#result-message'),
  playAgainButton: document.querySelector('#play-again-button'),
  changePlayerButton: document.querySelector('#change-player-button')
};

const game = {
  playerName: '',
  questionIndex: 0,
  score: 0,
  correctAnswers: 0,
  wrongAnswers: 0,
  answeredCurrentQuestion: false
};

function showScreen(screenToShow) {
  [elements.welcome, elements.quiz, elements.result].forEach((screen) => {
    screen.hidden = screen !== screenToShow;
  });
}

function resetGame() {
  game.questionIndex = 0;
  game.score = 0;
  game.correctAnswers = 0;
  game.wrongAnswers = 0;
  game.answeredCurrentQuestion = false;
  elements.liveScore.textContent = '0';
}

function startGame() {
  resetGame();
  elements.quizPlayerName.textContent = game.playerName;
  showScreen(elements.quiz);
  renderQuestion();
}

function renderQuestion() {
  const questionData = QUESTIONS[game.questionIndex];
  const questionNumber = game.questionIndex + 1;
  const progress = (questionNumber / QUESTIONS.length) * 100;

  game.answeredCurrentQuestion = false;
  elements.questionCounter.textContent = `QUESTION ${String(questionNumber).padStart(2, '0')} / ${String(QUESTIONS.length).padStart(2, '0')}`;
  elements.progressPercent.textContent = `${Math.round(progress)}% COMPLETE`;
  elements.progressFill.style.width = `${progress}%`;
  elements.progressBar.setAttribute('aria-valuenow', String(questionNumber));
  elements.questionTitle.textContent = questionData.question;
  elements.feedback.hidden = true;
  elements.feedback.textContent = '';
  elements.feedback.className = 'feedback';
  elements.nextButton.disabled = true;
  elements.nextButton.innerHTML = game.questionIndex === QUESTIONS.length - 1
    ? 'See results <span aria-hidden="true">→</span>'
    : 'Next question <span aria-hidden="true">→</span>';

  elements.answerList.replaceChildren();

  LETTERS.forEach((letter) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'answer-button';
    button.dataset.answer = letter;

    const key = document.createElement('span');
    key.className = 'answer-key';
    key.textContent = letter;

    const answerText = document.createElement('span');
    answerText.textContent = questionData.options[letter];

    button.append(key, answerText);
    button.addEventListener('click', () => selectAnswer(letter));
    elements.answerList.append(button);
  });
}

function selectAnswer(selectedLetter) {
  if (game.answeredCurrentQuestion) return;

  const questionData = QUESTIONS[game.questionIndex];
  const isCorrect = selectedLetter === questionData.answer;
  game.answeredCurrentQuestion = true;

  if (isCorrect) {
    game.correctAnswers += 1;
    game.score += CORRECT_POINTS;
    elements.feedback.textContent = `Correct! You earned ${CORRECT_POINTS} points.`;
    elements.feedback.classList.add('success');
  } else {
    game.wrongAnswers += 1;
    game.score -= WRONG_POINTS;
    const correctText = questionData.options[questionData.answer];
    elements.feedback.textContent = `Not quite. You lost ${WRONG_POINTS} points. The correct answer is ${questionData.answer}: ${correctText}.`;
    elements.feedback.classList.add('error');
  }

  elements.liveScore.textContent = String(game.score);
  elements.feedback.hidden = false;
  elements.nextButton.disabled = false;

  elements.answerList.querySelectorAll('.answer-button').forEach((button) => {
    const answer = button.dataset.answer;
    button.disabled = true;
    if (answer === questionData.answer) {
      button.classList.add('correct');
    } else if (answer === selectedLetter) {
      button.classList.add('incorrect');
    } else {
      button.classList.add('muted');
    }
  });
}

function showResults() {
  const totalQuestions = QUESTIONS.length;
  const accuracy = (game.correctAnswers / totalQuestions) * 100;

  elements.resultPlayerName.textContent = game.playerName;
  elements.finalScore.textContent = String(game.score);
  elements.correctCount.textContent = String(game.correctAnswers);
  elements.wrongCount.textContent = String(game.wrongAnswers);
  elements.accuracyValue.textContent = `${Math.round(accuracy)}%`;

  if (accuracy === 100) {
    elements.resultMessage.textContent = 'Perfect round! You got every question right.';
  } else if (accuracy >= 60) {
    elements.resultMessage.textContent = 'Good effort! Keep practising and you will get even better.';
  } else {
    elements.resultMessage.textContent = 'Every round is practice. Try again and beat your score.';
  }

  showScreen(elements.result);
}

elements.startForm.addEventListener('submit', (event) => {
  event.preventDefault();
  const playerName = elements.playerNameInput.value.trim();

  if (!playerName) {
    elements.nameError.textContent = 'Please enter your name to start.';
    elements.playerNameInput.focus();
    return;
  }

  elements.nameError.textContent = '';
  game.playerName = playerName;
  startGame();
});

elements.rulesToggle.addEventListener('click', () => {
  const isExpanded = elements.rulesToggle.getAttribute('aria-expanded') === 'true';
  elements.rulesToggle.setAttribute('aria-expanded', String(!isExpanded));
  elements.rulesToggle.innerHTML = isExpanded
    ? 'How to play <span aria-hidden="true">＋</span>'
    : 'Hide rules <span aria-hidden="true">−</span>';
  elements.rulesPanel.hidden = isExpanded;
});

elements.nextButton.addEventListener('click', () => {
  if (!game.answeredCurrentQuestion) return;

  game.questionIndex += 1;
  if (game.questionIndex >= QUESTIONS.length) {
    showResults();
  } else {
    renderQuestion();
  }
});

elements.playAgainButton.addEventListener('click', startGame);
elements.changePlayerButton.addEventListener('click', () => {
  showScreen(elements.welcome);
  elements.playerNameInput.value = game.playerName;
  elements.playerNameInput.focus();
});

