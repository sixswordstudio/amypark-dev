(() => {
  const wide = matchMedia('(min-width: 1121px)');
  const concepts = new Map();
  let current = null;
  let pinned = false;
  let dismissTimer;

  function dismiss() {
    clearTimeout(dismissTimer);
    if (!current) return;
    current.term.setAttribute('aria-expanded', 'false');
    current.note.hidden = true;
    current = null;
    pinned = false;
  }

  function alignNote() {
    if (!current || !wide.matches) return;
    const { term, note } = current;
    const line = term.getBoundingClientRect();
    const lastTop = window.innerHeight - note.offsetHeight - 16;
    const top = line.top < window.innerHeight ? Math.min(line.top, lastTop) : line.top;
    const offset = top - note.parentElement.getBoundingClientRect().top;
    note.style.setProperty('--term-offset', offset + 'px');
  }

  function reveal(concept) {
    clearTimeout(dismissTimer);
    if (current === concept) return;
    dismiss();
    current = concept;
    concept.term.setAttribute('aria-expanded', 'true');
    concept.note.hidden = false;
    alignNote();
  }

  for (const note of document.querySelectorAll('.margin-note[id]')) {
    const paragraph = note.parentElement;
    const term = paragraph.querySelector('a[href="#' + note.id + '"]');
    if (!term) continue;

    const concept = { term, note };
    concepts.set(term.hash, concept);
    const definition = document.createElement('span');
    definition.id = note.id + '-text';
    definition.append(...note.childNodes);
    note.append(definition);
    note.dataset.term = term.textContent;
    note.hidden = true;

    // The original fragment link still works before enhancement and without JS.
    term.setAttribute('role', 'button');
    term.setAttribute('aria-expanded', 'false');
    term.setAttribute('aria-controls', note.id);
    term.setAttribute('aria-describedby', definition.id);
    term.addEventListener('pointerenter', event => {
      if (event.pointerType === 'touch') return;
      pinned = false;
      reveal(concept);
    });
    term.addEventListener('focus', () => {
      if (term.matches(':focus-visible')) reveal(concept);
    });
    term.addEventListener('keydown', event => {
      if (event.key === ' ') {
        event.preventDefault();
        if (!event.repeat) term.click();
      }
    });
    term.addEventListener('click', event => {
      event.preventDefault();
      // Mouse hover already revealed the note. Reserve toggling for taps and keys.
      if (event.pointerType === 'mouse' && wide.matches) return;
      if (current === concept && pinned) {
        dismiss();
        return;
      }
      reveal(concept);
      pinned = true;
      if (!wide.matches) note.scrollIntoView({ block: 'nearest', behavior: 'instant' });
    });

    // Let readers cross the gutter to read or select the definition.
    paragraph.addEventListener('pointerenter', () => {
      if (current === concept) clearTimeout(dismissTimer);
    });
    paragraph.addEventListener('pointerleave', () => {
      if (current === concept && !pinned && !term.matches(':focus-visible')) {
        dismissTimer = setTimeout(dismiss, 300);
      }
    });
    paragraph.addEventListener('focusout', event => {
      if (current === concept && !paragraph.contains(event.relatedTarget)) dismiss();
    });
  }

  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') dismiss();
  });
  document.addEventListener('click', event => {
    if (current && !current.term.contains(event.target) && !current.note.contains(event.target)) dismiss();
  });
  window.addEventListener('resize', alignNote);

  function followFragment() {
    const concept = concepts.get(location.hash);
    if (!concept) {
      dismiss();
      return;
    }
    reveal(concept);
    pinned = true;
    concept.note.scrollIntoView({ block: 'nearest', behavior: 'instant' });
  }

  window.addEventListener('hashchange', followFragment);
  followFragment();
})();
