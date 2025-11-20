const MOTTO = [
  'Щёлк-щёлк! Деревянные победы растут.',
  'Бобёр гордится тобой и твоей тарелкой.',
  'Вода реки бережёт тех, кто ест с любовью.',
  'Каждый приём пищи — как новое бревно в дамбе привычек.'
];

function animateStreak() {
  const element = document.querySelector('.streak-number');
  if (!element) return;
  const target = Number(element.dataset.streak || 0);
  let current = 0;
  const duration = 1200;
  const stepTime = Math.max(Math.floor(duration / (target || 1)), 20);
  const timer = setInterval(() => {
    current += 1;
    element.textContent = Math.min(current, target);
    if (current >= target) {
      clearInterval(timer);
    }
  }, stepTime);
}

function rotateSpeech() {
  const bubble = document.getElementById('beaver-speech');
  if (!bubble) return;
  const baseMessage = bubble.dataset.base;
  const pool = [...MOTTO];
  if (baseMessage) pool.push(baseMessage);
  setInterval(() => {
    const pick = pool[Math.floor(Math.random() * pool.length)];
    bubble.textContent = pick;
  }, 8000);
}

function enhanceChoices() {
  const choices = document.querySelectorAll('.choice input');
  if (!choices.length) return;
  choices.forEach((input) => {
    input.addEventListener('change', () => {
      choices.forEach((field) => {
        field.parentElement.classList.toggle('active', field.checked);
      });
    });
    input.parentElement.classList.toggle('active', input.checked);
  });
}

window.addEventListener('DOMContentLoaded', () => {
  animateStreak();
  rotateSpeech();
  enhanceChoices();
});
