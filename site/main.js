const STATUS_CLEAR_MS = 4000;

for (const button of document.querySelectorAll('[data-copy]')) {
  if (!navigator.clipboard?.writeText) continue;
  button.hidden = false;
  const install = button.closest('.install');
  const command = install.querySelector('code');
  const status = install.querySelector('[role="status"]');
  let clearTimer;
  let announceFrame;

  const announce = (message) => {
    clearTimeout(clearTimer);
    if (announceFrame !== undefined) cancelAnimationFrame(announceFrame);
    status.textContent = '';
    // Commit one painted frame with empty text so assistive tech sees a mutation on repeat clicks.
    announceFrame = requestAnimationFrame(() => {
      announceFrame = requestAnimationFrame(() => {
        announceFrame = undefined;
        status.textContent = message;
        clearTimer = setTimeout(() => {
          status.textContent = '';
        }, STATUS_CLEAR_MS);
      });
    });
  };

  button.addEventListener('click', async () => {
    let message = 'Command copied.';
    try {
      await navigator.clipboard.writeText(command.textContent);
    } catch {
      message = 'Clipboard unavailable. Select the command to copy it.';
    }
    announce(message);
  });
}

for (const list of document.querySelectorAll('[role="tablist"]')) {
  const tabs = [...list.querySelectorAll('[role="tab"]')];
  if (!tabs.length) continue;

  const select = (tab) => {
    for (const t of tabs) {
      t.setAttribute('aria-selected', String(t === tab));
      t.tabIndex = t === tab ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = t !== tab;
    }
  };

  const tabFromEvent = (event) => {
    const tab = event.target?.closest?.('[role="tab"]');
    return tab && list.contains(tab) ? tab : null;
  };

  list.hidden = false;
  select(tabs[0]);

  list.addEventListener('click', (event) => {
    const tab = tabFromEvent(event);
    if (tab) select(tab);
  });

  list.addEventListener('keydown', (event) => {
    const current = tabFromEvent(event);
    if (!current) return;
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    const index = tabs.indexOf(current);
    let next;
    if (event.key === 'ArrowRight') next = tabs[(index + 1) % tabs.length];
    else if (event.key === 'ArrowLeft') next = tabs[(index - 1 + tabs.length) % tabs.length];
    else if (event.key === 'Home') next = tabs[0];
    else if (event.key === 'End') next = tabs[tabs.length - 1];
    else return;
    event.preventDefault();
    select(next);
    next.focus();
  });
}
