import { shortenUrl } from './api.js';

const form = document.getElementById('shortenForm');
const longUrlInput = document.getElementById('longUrl');
const shortenBtn = document.getElementById('shortenBtn');
const errorMessage = document.getElementById('errorMessage');
const flyingLink = document.getElementById('flyingLink');
const lemurWrapper = document.getElementById('lemurWrapper');
const art = document.getElementById('art');
const holeOverlay = document.getElementById('holeOverlay');
const outputZone = document.getElementById('outputZone');
const shortUrlResult = document.getElementById('shortUrlResult');
const copyBtn = document.getElementById('copyBtn');

// Тайминги всей сцены (мс)
const T = {
  fly: 620,        // капсула летит в рот
  digestMin: 520,  // минимальное «переваривание» после глотания
  holeOpen: 300,   // отверстие раскрывается
  cardOut: 520,    // карточка вылезает и отъезжает в сторону
  hold: 2600,      // результат держится на экране
  clear: 260,      // результат убирается
};

let closeHoleTimer = null;
let animToken = 0; // защита от наложения циклов при повторном клике

const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

/**
 * Перезапуск CSS-анимации на элементе: снять класс, форсировать reflow, добавить.
 */
function restartClass(el, cls) {
  el.classList.remove(cls);
  void el.offsetWidth;
  el.classList.add(cls);
}

/**
 * Проверка корректности URL
 */
function isValidHttpUrl(string) {
  if (/\s/.test(string)) return false;

  try {
    const url = new URL(string);
    return (
      (url.protocol === 'http:' || url.protocol === 'https:') &&
      Boolean(url.hostname)
    );
  } catch {
    return false;
  }
}

function showError(text) {
  errorMessage.textContent = text;
  errorMessage.classList.add('visible');
  longUrlInput.classList.remove('invalid');
  void longUrlInput.offsetWidth; // перезапуск анимации тряски
  longUrlInput.classList.add('invalid');
}

function clearError() {
  errorMessage.textContent = '';
  errorMessage.classList.remove('visible');
  longUrlInput.classList.remove('invalid');
}

/**
 * Готовит капсулу к полёту: текст ссылки и расстояние полёта --dx (px).
 * И старт, и рот заданы в CSS-координатах сцены:
 *   left капсулы = x рта - dx   =>   dx = x рта - x старта.
 */
function prepareFlight() {
  flyingLink.textContent = longUrlInput.value.trim();
  flyingLink.style.removeProperty('--dx');
  flyingLink.style.removeProperty('--dy');
  flyingLink.classList.remove('animate-eat', 'show');

  const artRect = art.getBoundingClientRect();
  const style = getComputedStyle(document.documentElement);
  const mouthX = parseFloat(style.getPropertyValue('--mouth-x')) || 24;
  const narrow = window.matchMedia('(max-width: 1080px)').matches;
  const mouthLeft = (artRect.width * mouthX) / 100;

  // Стартовая левая граница капсулы (см. .flying-link в CSS)
  let startLeft = narrow ? artRect.width / 2 : mouthLeft - 218;
  // Не даём капсуле стартовать за левым краем экрана
  const minStartLeft = 12 + flyingLink.offsetWidth / 2 - artRect.left;
  if (startLeft < minStartLeft) startLeft = minStartLeft;

  flyingLink.style.setProperty('--dx', `${(mouthLeft - startLeft).toFixed(1)}px`);
  // На узком экране капсула стартует прямо над ртом и падает вниз
  flyingLink.style.setProperty('--dy', narrow ? `${(artRect.height * 0.42).toFixed(1)}px` : '0px');
}

/**
 * Полный цикл: запрос в API + синхронизированная анимация лемура
 */
async function handleShorten(longUrl) {
  const token = ++animToken;
  clearError();
  clearTimeout(closeHoleTimer);

  shortenBtn.disabled = true;
  outputZone.classList.remove('popped');
  holeOverlay.classList.remove('active');
  lemurWrapper.classList.remove('digesting', 'farting', 'eating');

  // Запрос уходит параллельно с анимацией
  const apiPromise = shortenUrl(longUrl).then(
    (data) => ({ ok: true, data }),
    (error) => ({ ok: false, error }),
  );

  // Стартовая позиция: ровно у правого края карточки ввода, на высоте рта
  prepareFlight();
  void flyingLink.offsetWidth;
  flyingLink.classList.add('show');
  restartClass(lemurWrapper, 'eating');
  restartClass(flyingLink, 'animate-eat');

  await wait(T.fly);
  if (token !== animToken) return;
  flyingLink.classList.remove('animate-eat', 'show');

  // Шаг 2: лемур переваривает, пока не придёт ответ
  lemurWrapper.classList.remove('eating');
  lemurWrapper.classList.add('digesting');

  try {
    const [settled] = await Promise.all([apiPromise, wait(T.digestMin)]);
    if (token !== animToken) return;
    lemurWrapper.classList.remove('digesting');

    if (!settled.ok) throw settled.error;

    const result = settled.data;

    // Шаг 3: отверстие раскрывается из точки на попе
    restartClass(lemurWrapper, 'farting');
    holeOverlay.classList.add('active');
    await wait(T.holeOpen);
    if (token !== animToken) return;

    // Шаг 4: из отверстия вылезает короткая ссылка
    shortUrlResult.href = result.shortUrl;
    shortUrlResult.textContent = result.shortUrl.replace(/^https?:\/\//, '');
    outputZone.classList.add('popped');

    // Шаг 5: держим карточку, затем всё убираем и отверстие закрывается
    closeHoleTimer = setTimeout(() => {
      if (token !== animToken) return;
      outputZone.classList.remove('popped');
      closeHoleTimer = setTimeout(() => {
        if (token !== animToken) return;
        holeOverlay.classList.remove('active');
      }, T.clear);
    }, T.hold + T.cardOut);
  } catch (error) {
    if (token !== animToken) return;
    lemurWrapper.classList.remove('digesting', 'farting', 'eating');
    holeOverlay.classList.remove('active');
    outputZone.classList.remove('popped');
    showError(error.message || 'Не удалось сократить ссылку');
  } finally {
    if (token === animToken) shortenBtn.disabled = false;
  }
}

form.addEventListener('submit', (e) => {
  e.preventDefault();
  const rawValue = longUrlInput.value.trim();

  if (!rawValue) {
    showError('Введите ссылку, чтобы лемуру было что съесть');
    longUrlInput.focus();
    return;
  }

  const normalizedUrl = /^https?:\/\//i.test(rawValue) ? rawValue : `https://${rawValue}`;

  if (!isValidHttpUrl(normalizedUrl)) {
    showError('Похоже, это некорректный URL');
    longUrlInput.focus();
    return;
  }

  handleShorten(normalizedUrl);
});

copyBtn.addEventListener('click', async () => {
  const urlToCopy = shortUrlResult.href;
  if (!urlToCopy || urlToCopy === '#') return;

  try {
    await navigator.clipboard.writeText(urlToCopy);
    const originalText = copyBtn.textContent;
    copyBtn.textContent = 'Скопировано!';
    copyBtn.classList.add('copied');

    setTimeout(() => {
      copyBtn.textContent = originalText;
      copyBtn.classList.remove('copied');
    }, 2000);
  } catch {
    showError('Не удалось скопировать в буфер обмена');
  }
});
