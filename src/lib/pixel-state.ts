// Pure pixel theme state helpers (query parsing, localStorage sync, and companion mood events).
// Kept tiny and dependency-free so unit tests and lightweight islands can import it safely.
import { PIXEL_KEY } from './keys.ts';

export type CompanionMood = 'idle' | 'hover' | 'celebrate' | 'correct' | 'wrong';

export function parsePixelQuery(search: string): boolean | null {
  try {
    const raw = new URLSearchParams(search).get('pixel');
    if (!raw) return null;
    const norm = raw.trim().toLowerCase();
    if (norm === 'off' || norm === 'default' || norm === 'none') return false;
    if (norm === 'on' || norm === 'v1') return true;
    return null;
  } catch {
    return null;
  }
}

export function isPixelEnabled(): boolean {
  try {
    return localStorage.getItem(PIXEL_KEY) !== 'off';
  } catch {
    return true;
  }
}

export function applyPixelEnabled(enabled: boolean): void {
  try {
    localStorage.setItem(PIXEL_KEY, enabled ? 'on' : 'off');
  } catch {
    /* private browsing */
  }
  if (typeof document !== 'undefined') {
    if (enabled) document.documentElement.dataset.pixel = 'on';
    else delete document.documentElement.dataset.pixel;
  }
  if (typeof window !== 'undefined') {
    window.dispatchEvent(new CustomEvent('stackmastery:pixel-change', { detail: { enabled } }));
  }
}

export function emitCompanionMood(mood: CompanionMood, label?: string): void {
  if (typeof window === 'undefined') return;
  window.dispatchEvent(new CustomEvent('stackmastery:companion-mood', { detail: { mood, label } }));
}
