// Cyber-Blueprint pixel runtime: dynamically loaded only when html[data-pixel="on"].
// Mounts the bare animated Packet-Bot Drone sprite button on study pages (hidden on Landing).
import { h } from './dom.ts';
import { getLang, registerUiDict, t } from './i18n.ts';
import type { CompanionMood } from './pixel-state.ts';

let initialized = false;
let moodTimer: ReturnType<typeof setTimeout> | null = null;

function isPixelActive(): boolean {
  return document.documentElement.dataset.pixel === 'on';
}

export async function initPixelRuntime(): Promise<void> {
  if (initialized || typeof document === 'undefined') return;
  initialized = true;

  if (getLang() === 'id') {
    try {
      const mod = (await import('../data/id/ui-pixel.js')) as { default: Record<string, string> };
      registerUiDict(mod.default);
    } catch {
      /* fallback to English strings */
    }
  }

  let activeMood: CompanionMood = 'idle';
  const spriteEl = h('span', { class: 'px-companion-sprite', 'data-mood': 'idle', 'aria-hidden': 'true' });

  const setMood = (mood: CompanionMood, durationMs = 0): void => {
    activeMood = mood;
    if (!isPixelActive()) return;
    spriteEl.dataset.mood = mood;

    if (moodTimer) {
      clearTimeout(moodTimer);
      moodTimer = null;
    }
    if (durationMs > 0) {
      moodTimer = setTimeout(() => {
        moodTimer = null;
        if (isPixelActive()) setMood('idle', 0);
      }, durationMs);
    }
  };

  let dockEl: HTMLElement | null = null;

  const ensureDock = (): HTMLElement => {
    if (dockEl) return dockEl;
    const companionBtn = h(
      'button',
      {
        type: 'button',
        class: 'px-companion-btn',
        'aria-label': t('Tap study companion'),
        title: t('Tap study companion'),
        onclick: () => setMood('celebrate', 2200),
        onmouseenter: () => {
          if (activeMood === 'idle') setMood('hover', 0);
        },
        onmouseleave: () => {
          if (activeMood === 'hover') setMood('idle', 0);
        },
      },
      spriteEl,
    );

    const el = h('aside', { class: 'px-dock', 'aria-label': t('Study companion') }, companionBtn);
    dockEl = el;
    document.body.append(el);
    return el;
  };

  const sync = (): void => {
    if (!isPixelActive() || document.body.classList.contains('is-landing')) {
      if (dockEl) {
        dockEl.remove();
        dockEl = null;
      }
      return;
    }
    ensureDock();
    setMood(activeMood, 0);
  };

  sync();

  window.addEventListener('stackmastery:pixel-change', () => sync());
  window.addEventListener('stackmastery:companion-mood', (ev: Event) => {
    const mood = (ev as CustomEvent<{ mood?: CompanionMood }>).detail?.mood;
    if (mood && isPixelActive()) setMood(mood, 2200);
  });
}
