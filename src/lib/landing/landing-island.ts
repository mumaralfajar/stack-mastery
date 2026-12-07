// Landing page hydration: legacy hash bridge, theme/language switchers, smooth scroll,
// track category filter, and lightweight localStorage progress indicators.
// Kept tiny on purpose: zero curriculum data, state store, or full i18n dictionary imports.
import '../../scripts/legacy-bridge.ts';
import { LANG_KEY, STORAGE_KEY } from '../keys.ts';
import { alternateUrl, isLang } from '../routes.ts';
import { toggleStoredTheme } from '../theme.ts';
import type { Lang } from '../types.ts';

interface LandingPayload {
  lang?: string;
  i18n?: Record<string, string>;
}

function readLandingData(): LandingPayload {
  try {
    return JSON.parse(document.getElementById('landing-data')?.textContent || '{}') as LandingPayload;
  } catch {
    return {};
  }
}

export function hydrateLanding(root: HTMLElement): () => void {
  const data = readLandingData();
  const lang: Lang = isLang(data.lang) ? data.lang : 'en';
  const dict = data.i18n || {};
  const T = (key: string, vars?: Record<string, string | number>): string => {
    const s = dict[key] ?? key;
    return vars ? s.replace(/\{(\w+)\}/g, (m, k: string) => (k in vars ? String(vars[k]) : m)) : s;
  };
  const $ = <E extends Element>(sel: string): E | null => root.querySelector<E>(sel);

  for (const btn of root.querySelectorAll<HTMLElement>('[data-scroll-to]')) {
    btn.addEventListener('click', () => {
      const target = document.getElementById(btn.dataset.scrollTo || '');
      if (!target) return;
      const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
      target.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    });
  }

  $('[data-theme-toggle]')?.addEventListener('click', () => {
    toggleStoredTheme();
  });

  const langLink = $<HTMLAnchorElement>('a[data-set-lang]');
  if (langLink && isLang(langLink.dataset.setLang)) {
    const target = langLink.dataset.setLang;
    langLink.href = alternateUrl(target, location.pathname, location.search);
    langLink.addEventListener('click', () => {
      try {
        localStorage.setItem(LANG_KEY, target);
      } catch {
        /* private mode */
      }
    });
  }

  // Track category filter inside the hero picker card.
  const filterBtns = root.querySelectorAll<HTMLButtonElement>('.lp-filters button[data-filter]');
  const cards = root.querySelectorAll<HTMLAnchorElement>('.lp-track-card[data-track-id]');
  for (const btn of filterBtns) {
    btn.addEventListener('click', () => {
      const active = btn.dataset.filter || 'all';
      for (const b of filterBtns) b.setAttribute('aria-pressed', String(b === btn));
      for (const card of cards) {
        card.hidden = active !== 'all' && card.dataset.cat !== active;
      }
    });
  }

  // Lightweight localStorage progress updater per track card + overall indicator.
  const overallEl = $<HTMLElement>('[data-overall-progress]');
  const syncProgress = (): void => {
    const totals: Record<string, number> = {};
    let totalPts = 0;
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw) as {
          lessons?: Record<string, { read?: boolean; quiz?: boolean; teach?: boolean }>;
        };
        if (parsed.lessons && typeof parsed.lessons === 'object') {
          for (const [k, lp] of Object.entries(parsed.lessons)) {
            if (!lp || typeof lp !== 'object') continue;
            const slash = k.indexOf('/');
            if (slash <= 0) continue;
            const tid = k.slice(0, slash);
            const pts = (lp.read ? 1 : 0) + (lp.quiz ? 1 : 0) + (lp.teach ? 1 : 0);
            totals[tid] = (totals[tid] || 0) + pts;
            totalPts += pts;
          }
        }
      }
    } catch {
      /* ignore private mode or malformed storage */
    }

    let allLessonsCount = 0;
    for (const card of cards) {
      const tid = card.dataset.trackId || '';
      const count = Number(card.dataset.lessonCount || 0);
      allLessonsCount += count;
      const pts = totals[tid] || 0;
      const pct = count > 0 ? Math.min(100, Math.round((pts / (count * 3)) * 100)) : 0;

      const pctEl = card.querySelector<HTMLElement>('[data-track-pct]');
      if (pctEl) {
        pctEl.textContent = `${pct}%`;
        pctEl.hidden = pct === 0;
      }
      const barFill = card.querySelector<HTMLElement>('.lp-track-bar > i');
      if (barFill) barFill.style.width = `${pct}%`;
      card.dataset.hasProgress = String(pct > 0);
      card.dataset.mastered = String(pct >= 100);
    }

    if (overallEl) {
      const overallPct = allLessonsCount > 0 ? Math.min(100, Math.round((totalPts / (allLessonsCount * 3)) * 100)) : 0;
      overallEl.textContent = T('{pct}% complete', { pct: overallPct });
      overallEl.hidden = overallPct === 0;
    }
  };

  const onStorage = (ev: StorageEvent): void => {
    if (!ev.key || ev.key === STORAGE_KEY) syncProgress();
  };
  const onPageShow = (e: PageTransitionEvent): void => {
    if (e.persisted) syncProgress();
  };

  syncProgress();
  void lang;
  window.addEventListener('storage', onStorage);
  addEventListener('pageshow', onPageShow);

  return () => {
    window.removeEventListener('storage', onStorage);
    removeEventListener('pageshow', onPageShow);
  };
}

const landingRoot = document.querySelector<HTMLElement>('.lp-root');
if (landingRoot && !document.documentElement.hasAttribute('data-legacy-redirect')) {
  hydrateLanding(landingRoot);
}
