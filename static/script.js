/* ── State ─────────────────────────────────────────── */
let currentCard = null;   // card object from /api/card
let answered    = false;  // has the user picked an answer yet?

/* ── DOM refs ───────────────────────────────────────── */
const sentenceEl   = document.getElementById('sentence');
const answerRow    = document.getElementById('answer-row');
const ansBtns      = Array.from(document.querySelectorAll('.ans-btn'));
const flipBtn      = document.getElementById('flip-btn');
const cardFront    = document.getElementById('card-front');
const cardBack     = document.getElementById('card-back');
const translationEl = document.getElementById('translation');
const retourBtn    = document.getElementById('retour-btn');
const nextBtn      = document.getElementById('next-btn');

/* ── Load a random card ─────────────────────────────── */
async function loadCard() {
  answered = false;
  nextBtn.classList.add('hidden');
  cardBack.classList.add('hidden');
  cardFront.classList.remove('hidden');

  // Reset buttons
  ansBtns.forEach(b => {
    b.disabled = false;
    b.className = 'ans-btn';
  });

  const resp = await fetch('/api/card');
  if (!resp.ok) { sentenceEl.textContent = 'Error loading card.'; return; }

  currentCard = await resp.json();

  // Render sentence: replace __ with a styled blank span
  sentenceEl.innerHTML = formatSentence(currentCard.sentence, null, null);
  translationEl.textContent = currentCard.translation;
}

/* ── Format sentence HTML ───────────────────────────── */
function formatSentence(raw, chosenPrep, correctPrep) {
  // chosenPrep / correctPrep are null when displaying the unanswered card
  if (chosenPrep === null) {
    // Show the blank as underscores
    return raw.replace('__', '<span class="blank">__</span>');
  }

  const wasCorrect = (chosenPrep === correctPrep);

  if (wasCorrect) {
    // Show chosen word (= correct) underlined in green
    const display = chosenPrep === '' ? '-' : chosenPrep;
    return raw.replace('__', `<span class="correct-word">${display}</span>`);
  } else {
    // Show chosen word struck-through in red, then show correct word underlined
    const shownWrong   = chosenPrep === '' ? '-' : chosenPrep;
    const shownCorrect = correctPrep === '' ? '-' : correctPrep;
    return raw.replace(
      '__',
      `<span class="wrong-word">${shownWrong}</span>&thinsp;<span class="correct-word">${shownCorrect}</span>`
    );
  }
}

/* ── Handle an answer button click ─────────────────── */
async function handleAnswer(btn, chosenValue) {
  if (answered || !currentCard) return;
  answered = true;

  // Disable all buttons
  ansBtns.forEach(b => b.disabled = true);

  const resp = await fetch('/api/answer', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ card_id: currentCard.id, answer: chosenValue }),
  });
  const result = await resp.json();

  // Style the clicked button
  btn.classList.add(result.correct ? 'selected-correct' : 'selected-wrong');

  // If wrong, also highlight the correct button
  if (!result.correct) {
    ansBtns.forEach(b => {
      if (b.dataset.value === result.correct_prep) {
        b.classList.add('selected-correct');
      }
    });
  }

  // Update sentence to show the answer
  sentenceEl.innerHTML = formatSentence(
    currentCard.sentence,
    chosenValue,
    result.correct_prep
  );

  nextBtn.classList.remove('hidden');
}

/* ── Flip to translation ────────────────────────────── */
flipBtn.addEventListener('click', () => {
  cardFront.classList.add('hidden');
  cardBack.classList.remove('hidden');
});

/* ── Retour: flip back to question ─────────────────── */
retourBtn.addEventListener('click', () => {
  cardBack.classList.add('hidden');
  cardFront.classList.remove('hidden');
});

/* ── Next card ──────────────────────────────────────── */
nextBtn.addEventListener('click', loadCard);

/* ── Wire answer buttons ────────────────────────────── */
ansBtns.forEach(btn => {
  btn.addEventListener('click', () => handleAnswer(btn, btn.dataset.value));
});

/* ── Start ──────────────────────────────────────────── */
loadCard();
