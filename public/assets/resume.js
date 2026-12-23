class ResumeReader {
  constructor(controls, panel) {
    this.controls = controls;
    this.panel = panel;
    this.tabs = [...controls.querySelectorAll('[data-edition]')];
    this.topics = [...controls.querySelectorAll('[data-topic]')];
    this.items = [...panel.querySelectorAll('[data-resume-item]')];
    this.groups = [...panel.querySelectorAll('[data-resume-group]')].reverse();
    this.timelineHeading = panel.querySelector('#professional-experience');
    this.timeline = [...this.timelineHeading.parentElement.querySelectorAll(':scope > .resume-role')];
    this.careerTimeline = [...this.timeline].sort((first, second) =>
      (Number(first.dataset.careerOrder) || Number.MAX_SAFE_INTEGER) - (Number(second.dataset.careerOrder) || Number.MAX_SAFE_INTEGER)
    );
    this.evidence = [...panel.querySelectorAll('[data-evidence]')];
    this.contents = [...panel.querySelectorAll('.resume-contents a')].map(link => ({
      entry: link.closest('li'),
      heading: document.getElementById(link.hash.slice(1)),
    }));
    const contentsMenu = panel.querySelector('.resume-contents');
    const wideLayout = matchMedia('(min-width: 1200px)');
    contentsMenu.open = wideLayout.matches;
    wideLayout.addEventListener('change', event => {
      contentsMenu.open = event.matches;
    });
    this.status = controls.querySelector('[role="status"]');
    this.topic = this.topics[0];

    controls.querySelector('.resume-editions').setAttribute('role', 'tablist');
    panel.setAttribute('role', 'tabpanel');
    panel.tabIndex = 0;
    for (const tab of this.tabs) {
      tab.id = 'resume-tab-' + tab.dataset.edition;
      tab.setAttribute('role', 'tab');
      tab.setAttribute('aria-controls', panel.id);
      tab.addEventListener('click', () => this.selectEdition(tab));
      tab.addEventListener('keydown', event => this.navigateTabs(event, tab));
    }
    for (const topic of this.topics) {
      topic.addEventListener('click', () => {
        this.topic = topic;
        this.updateHighlights();
      });
    }

    this.selectEdition(this.tabs[0]);
    this.controls.hidden = false;
  }

  selectEdition(tab) {
    for (const candidate of this.tabs) {
      const selected = candidate === tab;
      candidate.setAttribute('aria-selected', selected);
      candidate.tabIndex = selected ? 0 : -1;
    }
    this.panel.setAttribute('aria-labelledby', tab.id);

    const edition = tab.dataset.edition;
    const roles = edition === 'career' ? this.careerTimeline : this.timeline;
    this.timelineHeading.after(...roles);
    for (const item of this.items) {
      item.hidden = edition !== 'chronological' && !item.dataset.editions.split(' ').includes(edition);
    }
    for (const group of this.groups) {
      group.hidden = !group.querySelector('[data-resume-item]:not([hidden])');
    }
    for (const { entry, heading } of this.contents) {
      entry.hidden = Boolean(heading.closest('[hidden]'));
    }
    this.updateHighlights();
  }

  updateHighlights() {
    const topic = this.topic.dataset.topic;
    this.panel.dataset.highlight = topic;
    const matches = this.evidence.filter(item =>
      !item.closest('[hidden]') && item.dataset.evidence.split(' ').includes(topic)
    ).length;
    for (const button of this.topics) {
      const selected = button === this.topic;
      button.setAttribute('aria-pressed', selected);
      const count = button.querySelector('.resume-topic-count');
      if (count) count.textContent = selected ? String(matches) : '';
    }

    const label = matches === 1 ? 'match' : 'matches';
    this.status.textContent = topic === 'all' ? '' : `${matches} ${label}`;
  }

  navigateTabs(event, tab) {
    const index = this.tabs.indexOf(tab);
    const last = this.tabs.length - 1;
    const targets = {
      ArrowLeft: (index + last) % this.tabs.length,
      ArrowRight: (index + 1) % this.tabs.length,
      Home: 0,
      End: last,
    };
    if (!Object.hasOwn(targets, event.key)) return;
    event.preventDefault();
    const target = this.tabs[targets[event.key]];
    this.selectEdition(target);
    target.focus();
  }
}

new ResumeReader(document.querySelector('.resume-controls'), document.getElementById('resume-edition-panel'));
