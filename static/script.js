/* ── State ─────────────────────────────────────────── */
let currentCard      = null;   // card object from /api/card
let answered         = false;  // has the user picked an answer this card?
let sessionActive    = false;  // is a practice session running?
let lastFreqPref     = null;   // freq_pref used for the last session
let lastSessionSize  = 10;     // session_size used for the last session

/* ── DOM refs ───────────────────────────────────────── */
const sentenceEl      = document.getElementById('sentence');
const ansBtns         = Array.from(document.querySelectorAll('.ans-btn'));
const flipBtn         = document.getElementById('flip-btn');
const cardFront       = document.getElementById('card-front');
const cardBack        = document.getElementById('card-back');
const completeCard    = document.getElementById('complete-card');
const completeMsgEl   = document.getElementById('complete-msg');
const translationEl   = document.getElementById('translation');
const retourBtn       = document.getElementById('retour-btn');
const nextBtn         = document.getElementById('next-btn');
const progressArea    = document.getElementById('progress-area');
const progressText    = document.getElementById('progress-text');
const progressFill    = document.getElementById('progress-bar-fill');
const prefsOverlay    = document.getElementById('prefs-overlay');
const prefsOpenBtn    = document.getElementById('prefs-open-btn');
const prefsCancelBtn  = document.getElementById('prefs-cancel-btn');
const startSessionBtn = document.getElementById('start-session-btn');
const newSessionBtn   = document.getElementById('new-session-btn');
const redoSessionBtn  = document.getElementById('redo-session-btn');
const sessionSizeInput = document.getElementById('session-size-input');
const freqRadios      = Array.from(document.querySelectorAll('input[name="freq"]'));

/* ── Preferences panel ──────────────────────────────── */

async function openPrefs() {
  try {
    const resp  = await fetch('/api/preferences');
    const prefs = await resp.json();
    sessionSizeInput.value = prefs.session_size || 10;
    const freqVal = prefs.freq_pref == null ? '' : String(prefs.freq_pref);
    freqRadios.forEach(r => { r.checked = (r.value === freqVal); });
  } catch (e) { /* keep current UI values on error */ }
  prefsOverlay.classList.remove('hidden');
}

function closePrefs() {
  prefsOverlay.classList.add('hidden');
}

prefsOpenBtn.addEventListener('click', openPrefs);
prefsCancelBtn.addEventListener('click', closePrefs);
// Click outside the panel to close
prefsOverlay.addEventListener('click', e => {
  if (e.target === prefsOverlay) closePrefs();
});

/* ── Session ────────────────────────────────────────── */

async function startSession() {
  const freqRadio = freqRadios.find(r => r.checked);
  const freqVal   = freqRadio ? freqRadio.value : '';
  const size      = parseInt(sessionSizeInput.value, 10) || 10;
  const freqPref  = freqVal === '' ? null : parseInt(freqVal, 10);

  lastFreqPref    = freqPref;
  lastSessionSize = size;

  // Save preferences persistently
  await fetch('/api/preferences', {
    method:  'POST',
    headers: { 'Content-Type': 'application/json' },
    body:    JSON.stringify({ freq_pref: freqPref, session_size: size }),
  });

  // Start the session on the server
  const resp = await fetch('/api/session/start', {
    method:  'POST',
    headers: { 'Content-Type': 'application/json' },
    body:    JSON.stringify({ freq_pref: freqPref, session_size: size }),
  });

  if (!resp.ok) {
    alert('No cards found for that frequency group. Try a different selection.');
    return;
  }

  const status  = await resp.json();
  sessionActive = true;
  updateProgressBar(status);
  closePrefs();
  loadCard();
}

async function redoSession() {
  const resp = await fetch('/api/session/redo', {
    method:  'POST',
    headers: { 'Content-Type': 'application/json' },
  });

  if (!resp.ok) {
    alert('Could not redo session. Please start a new session.');
    return;
  }

  const status  = await resp.json();
  sessionActive = true;
  updateProgressBar(status);
  loadCard();
}

startSessionBtn.addEventListener('click', startSession);
redoSessionBtn.addEventListener('click', redoSession);
newSessionBtn.addEventListener('click', openPrefs);

/* ── Progress bar ───────────────────────────────────── */

function updateProgressBar(status) {
  if (!status || !sessionActive) {
    progressArea.classList.add('hidden');
    return;
  }
  progressArea.classList.remove('hidden');
  progressText.textContent = `Mastered: ${status.mastered} / ${status.total}`;
  const pct = status.total > 0 ? (status.mastered / status.total) * 100 : 0;
  progressFill.style.width = pct + '%';
}

/* ── Card loading ───────────────────────────────────── */

async function loadCard() {
  answered = false;
  nextBtn.classList.add('hidden');
  cardBack.classList.add('hidden');
  completeCard.classList.add('hidden');
  cardFront.classList.remove('hidden');

  ansBtns.forEach(b => {
    b.disabled  = false;
    b.className = 'ans-btn';
  });

  const resp = await fetch('/api/card');
  if (!resp.ok) { sentenceEl.textContent = 'Error loading card.'; return; }

  currentCard = await resp.json();
  sentenceEl.innerHTML      = formatSentence(currentCard.sentence, null, null);
  translationEl.textContent = currentCard.translation;
}

/* ── Sentence formatting ────────────────────────────── */

function formatSentence(raw, chosenPrep, correctPrep) {
  const VOWELS = 'aeiouAEIOUàâäéèêëîïôùûüœæÀÂÄÉÈÊËÎÏÔÙÛÜŒÆ';

  // Returns true when 'de' should elide to 'd'' (next word starts with a vowel)
  function deElidesHere() {
    const idx = raw.indexOf('__');
    if (idx === -1) return false;
    const after = raw.slice(idx + 2).trimStart();
    return after.length > 0 && VOWELS.includes(after[0]);
  }

  // Display form of a preposition, applying de → d' elision when needed
  function displayForm(prep) {
    if (prep === '') return '-';
    if (prep === 'de' && deElidesHere()) return "d'";
    return prep;
  }

  // Replace __ in raw, consuming the trailing space when eliding 'de' to 'd''
  function replaceBlank(spanHtml, prepForElision) {
    if (prepForElision === 'de' && deElidesHere()) {
      const result = raw.replace('__ ', spanHtml);
      if (result !== raw) return result; // space was present and consumed
    }
    return raw.replace('__', spanHtml);
  }

  if (chosenPrep === null) {
    return raw.replace('__', '<span class="blank">__</span>');
  }
  const wasCorrect = (chosenPrep === correctPrep);
  if (wasCorrect) {
    const display = displayForm(chosenPrep);
    return replaceBlank(`<span class="correct-word">${display}</span>`, chosenPrep);
  } else {
    const shownWrong   = chosenPrep === '' ? '-' : chosenPrep;
    const shownCorrect = displayForm(correctPrep);
    return replaceBlank(
      `<span class="wrong-word">${shownWrong}</span>&thinsp;<span class="correct-word">${shownCorrect}</span>`,
      correctPrep
    );
  }
}

/* ── Answer handling ────────────────────────────────── */

async function handleAnswer(btn, chosenValue) {
  if (answered || !currentCard) return;
  answered = true;
  ansBtns.forEach(b => b.disabled = true);

  const resp = await fetch('/api/answer', {
    method:  'POST',
    headers: { 'Content-Type': 'application/json' },
    body:    JSON.stringify({ card_id: currentCard.id, answer: chosenValue }),
  });
  const result = await resp.json();

  // Style buttons
  btn.classList.add(result.correct ? 'selected-correct' : 'selected-wrong');
  if (!result.correct) {
    ansBtns.forEach(b => {
      if (b.dataset.value === result.correct_prep) b.classList.add('selected-correct');
    });
  }

  // Update sentence display
  sentenceEl.innerHTML = formatSentence(
    currentCard.sentence, chosenValue, result.correct_prep
  );

  // Handle session progress
  const ss = result.session_status;
  if (ss) {
    updateProgressBar(ss);
    if (ss.complete) {
      setTimeout(() => showComplete(ss.total), 600);
      return;
    }
  }

  nextBtn.classList.remove('hidden');
}

function showComplete(total) {
  cardFront.classList.add('hidden');
  cardBack.classList.add('hidden');
  nextBtn.classList.add('hidden');
  completeMsgEl.textContent = `🎉 Session complete! All ${total} cards mastered.`;
  completeCard.classList.remove('hidden');
  sessionActive = false;
}

/* ── Wire events ────────────────────────────────────── */

ansBtns.forEach(btn => {
  btn.addEventListener('click', () => handleAnswer(btn, btn.dataset.value));
});

flipBtn.addEventListener('click', () => {
  cardFront.classList.add('hidden');
  cardBack.classList.remove('hidden');
});

retourBtn.addEventListener('click', () => {
  cardBack.classList.add('hidden');
  cardFront.classList.remove('hidden');
});

nextBtn.addEventListener('click', loadCard);

/* ── Init ───────────────────────────────────────────── */
async function init() {
  const resp   = await fetch('/api/session/status');
  const status = await resp.json();
  if (status.active && !status.complete) {
    sessionActive = true;
    updateProgressBar(status);
    loadCard();
  } else {
    openPrefs();
  }
}
init();
