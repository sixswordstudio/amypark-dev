(() => {
  if (!('IntersectionObserver' in window)) return;

  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.nextElementSibling.removeAttribute('data-awaiting-reveal');
      observer.unobserve(entry.target);
    }
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0.25 });

  for (const paragraph of document.querySelectorAll('.annotated-paragraph > p')) {
    paragraph.nextElementSibling.setAttribute('data-awaiting-reveal', '');
    observer.observe(paragraph);
  }
})();
