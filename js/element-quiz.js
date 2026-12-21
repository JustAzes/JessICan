/* Gemeinsame Logik für die Element-Quizze (Pferd und Hund).
 *
 * Fragen und Bildpfad stehen in #quizData. Die Auswertung nutzt ausschließlich
 * lokale HTML-Vorlagen wie #profil-Holz oder #profil-Holz+Feuer.
 */
(function () {
  'use strict';

  function init() {
    var dataEl = document.getElementById('quizData');
    if (!dataEl) { return; }

    var cfg = JSON.parse(dataEl.textContent);

    var TOTAL = cfg.total || (cfg.questions ? cfg.questions.length : 0);
    var container = document.getElementById('quizContainer');
    if (!container) { return; }

    var letters = ['A', 'B', 'C', 'D', 'E'];
    var letterToElement = { 'A': 'Holz', 'B': 'Feuer', 'C': 'Erde', 'D': 'Metall', 'E': 'Wasser' };
    var elementOrder = ['Holz', 'Feuer', 'Erde', 'Metall', 'Wasser'];
    var elementSlug = { 'Holz': 'holz', 'Feuer': 'feuer', 'Erde': 'erde', 'Metall': 'metall', 'Wasser': 'wasser' };

    /* --- Fragen rendern --------------------------------------------------- */

    cfg.questions.forEach(function (q, idx) {
      var no = idx + 1;

      var card = document.createElement('fieldset');
      card.className = 'quiz-card';
      card.id = 'frage-' + no;

      var legend = document.createElement('legend');
      var num = document.createElement('span');
      num.className = 'quiz-card-no';
      num.textContent = 'Frage ' + no + ' von ' + TOTAL;
      var text = document.createElement('span');
      text.className = 'quiz-card-q';
      text.textContent = q.q;
      legend.appendChild(num);
      legend.appendChild(text);
      card.appendChild(legend);

      var options = document.createElement('div');
      options.className = 'quiz-options';

      q.a.forEach(function (answer, i) {
        var val = letters[i];
        var wrap = document.createElement('div');
        wrap.className = 'quiz-option';

        var input = document.createElement('input');
        input.type = 'radio';
        input.className = 'quiz-input';
        input.name = 'q' + no;
        input.id = 'q' + no + '_' + val;
        input.value = val;

        var label = document.createElement('label');
        label.setAttribute('for', input.id);
        label.appendChild(document.createTextNode(answer));

        wrap.appendChild(input);
        wrap.appendChild(label);
        options.appendChild(wrap);
      });

      card.appendChild(options);
      container.appendChild(card);
    });

    /* --- Fortschritt ------------------------------------------------------ */

    var progressBar = document.getElementById('quizProgress');
    var answeredCountEl = document.getElementById('answeredCount');
    var submitCountEl = document.getElementById('submitCount');

    function questionNames() {
      var names = [];
      for (var i = 1; i <= TOTAL; i++) { names.push('q' + i); }
      return names;
    }

    function countAnswered() {
      var answered = 0;
      questionNames().forEach(function (n, i) {
        var card = document.getElementById('frage-' + (i + 1));
        if (container.querySelector('input[name="' + n + '"]:checked')) {
          answered++;
          if (card) { card.classList.add('is-answered'); }
        } else if (card) {
          card.classList.remove('is-answered');
        }
      });
      if (progressBar) {
        progressBar.style.width = (answered / TOTAL * 100) + '%';
        progressBar.setAttribute('aria-valuenow', answered);
        progressBar.setAttribute('aria-valuemax', TOTAL);
      }
      if (answeredCountEl) { answeredCountEl.textContent = answered; }
      if (submitCountEl) { submitCountEl.textContent = answered; }
      return answered;
    }

    container.addEventListener('change', function (e) {
      if (e.target.classList && e.target.classList.contains('quiz-input')) { countAnswered(); }
    });

    /* --- Auswertung ------------------------------------------------------- */

    var resultBox = document.getElementById('resultBox');
    var resultNote = document.getElementById('resultNote');
    var resultCard = document.getElementById('resultCard');
    var resultKicker = document.getElementById('resultKicker');
    var resultTitle = document.getElementById('resultTitle');
    var resultText = document.getElementById('resultText');
    var img1 = document.getElementById('resultImg1');
    var img2 = document.getElementById('resultImg2');
    var mixPlus = document.getElementById('mixPlus');

    function setImage(img, element) {
      img.src = cfg.imgBase + elementSlug[element] + '.jpg';
      img.alt = 'Sinnbild für das Element ' + element;
      img.hidden = false;
    }

    function resetResult() {
      img1.hidden = true; img2.hidden = true; mixPlus.hidden = true;
      img1.removeAttribute('src'); img2.removeAttribute('src');
      img1.alt = ''; img2.alt = '';
      resultCard.className = 'quiz-result-card';
    }

    function evaluate() {
      var counts = { 'Holz': 0, 'Feuer': 0, 'Erde': 0, 'Metall': 0, 'Wasser': 0 };
      questionNames().forEach(function (n) {
        var checked = container.querySelector('input[name="' + n + '"]:checked');
        if (checked) {
          var el = letterToElement[checked.value];
          counts[el] = (counts[el] || 0) + 1;
        }
      });

      var answered = elementOrder.reduce(function (a, k) { return a + counts[k]; }, 0);

      resultBox.hidden = false;

      if (answered === 0) {
        resultNote.hidden = false;
        resultNote.textContent = 'Bitte beantworte mindestens eine Frage, um eine Tendenz zu erhalten.';
        resultCard.hidden = true;
        document.getElementById('frage-1').scrollIntoView({ behavior: 'smooth', block: 'start' });
        return;
      }

      resultNote.hidden = true;
      resultCard.hidden = false;
      resetResult();

      var max = Math.max.apply(null, elementOrder.map(function (k) { return counts[k]; }));
      var tops = elementOrder.filter(function (k) { return counts[k] === max && max > 0; });

      var primary = tops[0];
      var single = tops.length === 1;
      resultCard.className = 'quiz-result-card quiz-result--' + (single ? elementSlug[primary] : 'mix');
      resultKicker.textContent = single
        ? 'Dein Ergebnis · ' + counts[primary] + ' von ' + answered + ' Antworten'
        : 'Dein Ergebnis · Mischtyp';
      resultTitle.textContent = single ? 'Element ' + primary : tops.join(' + ');

      setImage(img1, primary);
      if (!single) {
        mixPlus.hidden = false;
        setImage(img2, tops[1]);
      }

      // Die Reihenfolge in elementOrder entspricht den IDs der Mischtypen.
      var profile = tops.length > 2 ? 'mix' : tops.join('+');
      var template = document.getElementById('profil-' + profile);
      resultText.replaceChildren(template.content.cloneNode(true));

      resultBox.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }

    var evalBtn = document.getElementById('evalBtn');
    if (evalBtn) { evalBtn.addEventListener('click', evaluate); }
    countAnswered();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
