const themeKey = 'kb-theme';
const root = document.documentElement;

try {
  if (localStorage.getItem(themeKey) === 'dark') {
    root.dataset.theme = 'dark';
  }
} catch {
  // Theme switching still works for the current page when storage is unavailable.
}

document.addEventListener('DOMContentLoaded', () => {
  const button = document.querySelector('.theme-button');
  if (!button) return;

  function updateButton() {
    button.textContent = root.dataset.theme === 'dark' ? 'Light' : 'Dark';
  }

  updateButton();
  button.hidden = false;
  button.addEventListener('click', () => {
    root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
    updateButton();
    try {
      localStorage.setItem(themeKey, root.dataset.theme);
    } catch {
      // The current page already reflects the selected theme.
    }
  });
});
