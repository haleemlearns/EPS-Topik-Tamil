const countries = [
  { ko: '한국', ta: 'தென் கொரியா', from: 'தென் கொரியாவை', en: 'Republic of Korea', flag: 'korea' },
  { ko: '네팔', ta: 'நேபாளம்', from: 'நேபாளத்தை', en: 'Nepal', flag: 'nepal' },
  { ko: '동티모르', ta: 'கிழக்கு திமோர்', from: 'கிழக்கு திமூரை', en: 'East Timor', flag: 'east_timor' },
  { ko: '라오스', ta: 'லாவோஸ்', from: 'லாவோஸை', en: 'Laos', flag: 'laos' },
  { ko: '몽골', ta: 'மங்கோலியா', from: 'மங்கோலியாவை', en: 'Mongolia', flag: 'mongolia' },
  { ko: '미얀마', ta: 'மியான்மர்', from: 'மியான்மரை', en: 'Myanmar', flag: 'myanmar' },
  { ko: '방글라데시', ta: 'வங்காளதேசம்', from: 'வங்காளதேசத்தை', en: 'Bangladesh', flag: 'bangladesh' },
  { ko: '베트남', ta: 'வியட்நாம்', from: 'வியட்நாமை', en: 'Vietnam', flag: 'vietnam' },
  { ko: '스리랑카', ta: 'இலங்கை', from: 'இலங்கையை', en: 'Sri Lanka', flag: 'sri_lanka' },
  { ko: '우즈베키스탄', ta: 'உஸ்பெகிஸ்தான்', from: 'உஸ்பெகிஸ்தானை', en: 'Uzbekistan', flag: 'uzbekistan' },
  { ko: '인도네시아', ta: 'இந்தோனேசியா', from: 'இந்தோனேசியாவை', en: 'Indonesia', flag: 'indonesia' },
  { ko: '중국', ta: 'சீனா', from: 'சீனாவை', en: 'China', flag: 'china' },
  { ko: '캄보디아', ta: 'கம்போடியா', from: 'கம்போடியாவை', en: 'Cambodia', flag: 'cambodia' },
  { ko: '키르기스스탄', ta: 'கிர்கிஸ்தான்', from: 'கிர்கிஸ்தானை', en: 'Kyrgyzstan', flag: 'kyrgyzstan' },
  { ko: '타지키스탄', ta: 'தஜிகிஸ்தான்', from: 'தஜிகிஸ்தானை', en: 'Tajikistan', flag: 'tajikistan' },
  { ko: '태국', ta: 'தாய்லாந்து', from: 'தாய்லாந்தை', en: 'Thailand', flag: 'thailand' },
  { ko: '파키스탄', ta: 'பாகிஸ்தான்', from: 'பாகிஸ்தானை', en: 'Pakistan', flag: 'pakistan' },
  { ko: '필리핀', ta: 'பிலிப்பைன்ஸ்', from: 'பிலிப்பைன்ஸை', en: 'The Philippines', flag: 'philippines' },
];

const jobs = [
  { ko: '학생', ta: 'மாணவர் / மாணவி', en: 'student', image: 'student' },
  { ko: '선생님', ta: 'ஆசிரியர்', en: 'teacher (honorific)', image: 'teacher' },
  { ko: '회사원', ta: 'நிறுவன ஊழியர்', en: 'company employee', image: 'company_employee' },
  { ko: '근로자', ta: 'தொழிலாளர்', en: 'worker', image: 'worker' },
  { ko: '경찰관', ta: 'காவல்துறை அதிகாரி', en: 'police officer', image: 'police_officer' },
  { ko: '소방관', ta: 'தீயணைப்புப் பணியாளர்', en: 'firefighter', image: 'firefighter' },
  { ko: '공무원', ta: 'அரசு அலுவலர்', en: 'public official', image: 'public_official' },
  { ko: '점원', ta: 'கடை ஊழியர்', en: 'clerk', image: 'clerk' },
  { ko: '의사', ta: 'மருத்துவர்', en: 'doctor', image: 'doctor' },
  { ko: '간호사', ta: 'செவிலியர்', en: 'nurse', image: 'nurse' },
  { ko: '요리사', ta: 'சமையல்காரர்', en: 'cook', image: 'cook' },
  { ko: '운전기사', ta: 'ஓட்டுநர்', en: 'driver', image: 'driver' },
  { ko: '기술자', ta: 'தொழில்நுட்ப நிபுணர்', en: 'technician', image: 'technician' },
  { ko: '목수', ta: 'தச்சர்', en: 'carpenter', image: 'carpenter' },
  { ko: '농부', ta: 'விவசாயி', en: 'farmer', image: 'farmer' },
  { ko: '어부', ta: 'மீனவர்', en: 'fisherperson', image: 'fisher' },
];

const countryGrid = document.querySelector('#country-grid');
const jobGrid = document.querySelector('#job-grid');

const navToggle = document.querySelector('.nav-toggle');
const primaryNav = document.querySelector('#primary-nav');
if (navToggle && primaryNav) {
  navToggle.addEventListener('click', () => {
    const expanded = navToggle.getAttribute('aria-expanded') === 'true';
    navToggle.setAttribute('aria-expanded', String(!expanded));
    primaryNav.classList.toggle('is-open', !expanded);
  });
  primaryNav.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', () => {
      navToggle.setAttribute('aria-expanded', 'false');
      primaryNav.classList.remove('is-open');
    });
  });
}

function renderCountryCard(country) {
  return `<article class="word-card">
    <img src="../assets/chapter01/flags/${country.flag}.png" alt="${country.ta} நாட்டின் கொடி" loading="lazy">
    <div><span class="word-korean" lang="ko">${country.ko}</span><span class="word-tamil">${country.ta}</span><span class="word-english">${country.en}</span></div>
  </article>`;
}

function renderJobCard(job) {
  return `<article class="word-card">
    <img src="../assets/chapter01/jobs/${job.image}.png" alt="${job.ta} பணியைக் குறிக்கும் படம்" loading="lazy">
    <div><span class="word-korean" lang="ko">${job.ko}</span><span class="word-tamil">${job.ta}</span><span class="word-english">${job.en}</span></div>
  </article>`;
}

if (countryGrid) countryGrid.innerHTML = countries.map(renderCountryCard).join('');
if (jobGrid) jobGrid.innerHTML = jobs.map(renderJobCard).join('');

// Switch between country and occupation vocabulary without reloading the lesson.
document.querySelectorAll('[data-vocab-tab]').forEach((tab) => {
  tab.addEventListener('click', () => {
    const showCountries = tab.dataset.vocabTab === 'countries';
    document.querySelectorAll('[data-vocab-tab]').forEach((item) => {
      const selected = item === tab;
      item.classList.toggle('active', selected);
      item.setAttribute('aria-selected', String(selected));
    });
    countryGrid.hidden = !showCountries;
    jobGrid.hidden = showCountries;
    countryGrid.setAttribute('aria-hidden', String(!showCountries));
    jobGrid.setAttribute('aria-hidden', String(showCountries));
  });
});

// Look for a matching user-provided audio file. MP3 is recommended; common
// browser-playable formats are checked so the learner need not edit the page.
const audioExtensions = ['mp3', 'm4a', 'ogg', 'wav', 'aac'];
async function configureAudio(card) {
  const track = card.dataset.track;
  const status = card.querySelector('.audio-status');
  const audio = card.querySelector('audio');
  if (!track || !status || !audio) return;
  card.classList.add('is-loading');
  status.textContent = `${track} கோப்பைத் தேடுகிறது…`;
  for (const extension of audioExtensions) {
    const path = `../audio/chapter-01/${track}.${extension}`;
    try {
      const response = await fetch(path, { method: 'HEAD', cache: 'no-store' });
      if (response.ok) {
        audio.src = path;
        audio.hidden = false;
        card.classList.remove('is-loading');
        card.classList.add('is-ready');
        status.textContent = `${track}.${extension} தயார் — Play அழுத்துங்கள்.`;
        return;
      }
    } catch (error) {
      // A local web server is required; the README explains how to start it.
      break;
    }
  }
  card.classList.remove('is-loading');
  status.classList.add('missing');
  status.textContent = `${track} இன்னும் சேர்க்கப்படவில்லை · audio/chapter-01/ இல் வைக்கவும்.`;
}

document.querySelectorAll('[data-track]').forEach(configureAudio);

document.querySelectorAll('[data-track] audio').forEach((audio) => {
  audio.addEventListener('error', () => {
    const status = audio.closest('[data-track]')?.querySelector('.audio-status');
    if (status) {
      status.classList.add('missing');
      status.textContent = 'கோப்பு கிடைத்தது; ஆனால் இந்த உலாவியில் இயக்க முடியவில்லை. MP3 வடிவத்தை முயற்சிக்கவும்.';
    }
  });
});

// Small, accessible copy buttons for Korean model phrases.
async function copyText(text) {
  if (navigator.clipboard && window.isSecureContext) {
    await navigator.clipboard.writeText(text);
    return;
  }
  const helper = document.createElement('textarea');
  helper.value = text;
  helper.setAttribute('readonly', '');
  helper.style.position = 'fixed';
  helper.style.opacity = '0';
  document.body.appendChild(helper);
  helper.select();
  document.execCommand('copy');
  helper.remove();
}

document.querySelectorAll('[data-copy]').forEach((button) => {
  button.addEventListener('click', async () => {
    const original = button.textContent;
    try {
      await copyText(button.dataset.copy);
      button.textContent = 'நகலெடுக்கப்பட்டது';
      window.setTimeout(() => { button.textContent = original; }, 1400);
    } catch (error) {
      button.textContent = 'நகலெடுக்க முடியவில்லை';
      window.setTimeout(() => { button.textContent = original; }, 1600);
    }
  });
});

function wireQuiz(quiz) {
  if (!quiz) return;
  quiz.querySelectorAll('.quiz-card').forEach((card) => {
    const buttons = [...card.querySelectorAll('[data-option]')];
    const feedback = card.querySelector('.quiz-feedback');
    buttons.forEach((button) => {
      button.addEventListener('click', () => {
        if (card.dataset.locked === 'true') return;
        const isCorrect = button.dataset.option === card.dataset.answer;
        buttons.forEach((option) => {
          option.setAttribute('aria-pressed', String(option === button));
          option.classList.remove('correct-option', 'wrong-option');
        });
        button.classList.add(isCorrect ? 'correct-option' : 'wrong-option');
        if (feedback) {
          feedback.className = `quiz-feedback ${isCorrect ? 'is-correct' : 'is-wrong'}`;
          feedback.textContent = isCorrect
            ? `சரி! ${card.dataset.explanation || ''}`
            : 'இன்னும் சரியில்லை — வேறு பதிலை முயற்சி செய்யுங்கள்.';
        }
        if (isCorrect) {
          card.dataset.locked = 'true';
          buttons.forEach((option) => { option.disabled = true; });
        }
        updateListeningScore();
      });
    });
  });
}

function updateListeningScore() {
  const quiz = document.querySelector('#listening-quiz');
  const output = document.querySelector('#listening-score');
  if (!quiz || !output) return;
  const cards = [...quiz.querySelectorAll('.quiz-card')];
  const correct = cards.filter((card) => card.dataset.locked === 'true').length;
  output.textContent = `${correct} / ${cards.length}`;
}

wireQuiz(document.querySelector('#reading-quiz'));
wireQuiz(document.querySelector('#listening-quiz'));

const resetButton = document.querySelector('[data-reset-quiz="listening-quiz"]');
if (resetButton) {
  resetButton.addEventListener('click', () => {
    const quiz = document.querySelector('#listening-quiz');
    quiz.querySelectorAll('.quiz-card').forEach((card) => {
      delete card.dataset.locked;
      card.querySelectorAll('[data-option]').forEach((button) => {
        button.disabled = false;
        button.classList.remove('correct-option', 'wrong-option');
        button.setAttribute('aria-pressed', 'false');
      });
      const feedback = card.querySelector('.quiz-feedback');
      feedback.textContent = '';
      feedback.className = 'quiz-feedback';
    });
    updateListeningScore();
  });
}

// Build a personal intro from the learner's selections.
const nameInput = document.querySelector('#name-input');
const countrySelect = document.querySelector('#country-input');
const jobSelect = document.querySelector('#job-input');
const introOutput = document.querySelector('#intro-output');
const introTranslation = document.querySelector('#intro-translation');

if (countrySelect) {
  countries.forEach((country) => {
    const option = document.createElement('option');
    option.value = country.ko;
    option.textContent = `${country.ta} · ${country.ko}`;
    option.dataset.tamil = country.ta;
    option.dataset.from = country.from;
    countrySelect.appendChild(option);
  });
}
if (jobSelect) {
  jobs.forEach((job) => {
    const option = document.createElement('option');
    option.value = job.ko;
    option.textContent = `${job.ta} · ${job.ko}`;
    option.dataset.tamil = job.ta;
    jobSelect.appendChild(option);
  });
}

function updateIntro() {
  if (!introOutput) return;
  const name = nameInput.value.trim() || '[이름]';
  const selectedCountry = countrySelect.options[countrySelect.selectedIndex];
  const countryKo = countrySelect.value || '[나라]';
  const countryFromTa = selectedCountry?.dataset.from || '[நாட்டை]';
  const selectedJob = jobSelect.options[jobSelect.selectedIndex];
  const jobKo = jobSelect.value || '[직업]';
  const jobTa = selectedJob?.dataset.tamil || '[தொழில்]';
  introOutput.textContent = `안녕하세요?\n저는 ${name}입니다.\n저는 ${countryKo} 사람입니다.\n저는 ${jobKo}입니다.\n잘 부탁드립니다.`;
  introTranslation.textContent = `வணக்கம் · நான் ${name === '[이름]' ? '[பெயர்]' : name} · நான் ${countryFromTa}ச் சேர்ந்தவன் / சேர்ந்தவள் · நான் ${jobTa} · உங்களுடன் நல்லுறவை எதிர்பார்க்கிறேன்.`;
}

[nameInput, countrySelect, jobSelect].filter(Boolean).forEach((input) => {
  input.addEventListener('input', updateIntro);
  input.addEventListener('change', updateIntro);
});
updateIntro();

const copyIntroButton = document.querySelector('#copy-intro');
if (copyIntroButton) {
  copyIntroButton.addEventListener('click', async () => {
    const status = document.querySelector('#copy-status');
    try {
      await copyText(introOutput.textContent);
      status.textContent = 'கொரிய அறிமுகம் நகலெடுக்கப்பட்டது.';
    } catch (error) {
      status.textContent = 'நகலெடுக்க முடியவில்லை; உரையைத் தேர்ந்தெடுத்து நகலெடுக்கவும்.';
    }
  });
}
