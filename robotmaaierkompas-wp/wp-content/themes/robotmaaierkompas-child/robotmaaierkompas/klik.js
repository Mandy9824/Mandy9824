/* robotmaaierkompas.nl — klik.js (1.3.17): telt klikken op partnerknoppen (bol.com, Coolblue, Amazon).
   Stuurt met navigator.sendBeacon alleen winkel, model en het pad van de pagina naar de eigen site (inc/klikmeting.php).
   Geen cookie, geen lokale opslag, geen andere gegevens. De link zelf blijft ongewijzigd en de klik wordt niet vertraagd. */
(function () {
  'use strict';
  if (!navigator.sendBeacon || !document.addEventListener) return;
  var URL = (window.rmkKlik && window.rmkKlik.url) || '/wp-json/rmk/v1/klik';
  var SOORTEN = [
    ['bol', 'data-rmk-bol-model'],
    ['coolblue', 'data-rmk-cb-model'],
    ['amazon', 'data-rmk-amazon']
  ];
  function meld(e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a || !/(^|\s)sponsored(\s|$)/.test(a.getAttribute('rel') || '')) return;
    for (var i = 0; i < SOORTEN.length; i++) {
      var w = a.closest('[' + SOORTEN[i][1] + ']');
      if (!w) continue;
      var model = w.getAttribute(SOORTEN[i][1]);
      if (!/^M\d{3}$/.test(model)) return;
      try {
        navigator.sendBeacon(URL, new Blob([JSON.stringify({ w: SOORTEN[i][0], m: model, p: location.pathname })], { type: 'text/plain' }));
      } catch (x) { /* nooit de klik zelf hinderen */ }
      return;
    }
  }
  document.addEventListener('click', meld, true);
  document.addEventListener('auxclick', function (e) { if (e.button === 1) meld(e); }, true);   /* middelste knop: nieuw tabblad */
})();
