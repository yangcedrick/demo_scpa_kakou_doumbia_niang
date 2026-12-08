// Menu téléphone, apparition des sections, bouton « haut de page »
(function () {
  var bouton = document.querySelector('.menu-bouton');
  var nav = document.getElementById('nav');
  if (bouton && nav) {
    bouton.addEventListener('click', function () {
      var ouvert = nav.classList.toggle('ouvert');
      bouton.setAttribute('aria-expanded', ouvert ? 'true' : 'false');
    });
  }

  var blocs = document.querySelectorAll('.apparait');
  if ('IntersectionObserver' in window) {
    var obs = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('vu'); obs.unobserve(e.target); }
      });
    }, { threshold: 0, rootMargin: '0px 0px -40px 0px' });
    blocs.forEach(function (b) { obs.observe(b); });
    // Filet de sécurité : tout est visible au bout de 2,5 s quoi qu'il arrive
    setTimeout(function () { blocs.forEach(function (b) { b.classList.add('vu'); }); }, 2500);
  } else {
    blocs.forEach(function (b) { b.classList.add('vu'); });
  }

  var haut = document.querySelector('.haut-de-page');
  if (haut) {
    window.addEventListener('scroll', function () {
      haut.classList.toggle('visible', window.scrollY > 600);
    }, { passive: true });
  }

  var an = document.getElementById('annee');
  if (an) an.textContent = new Date().getFullYear();
})();
