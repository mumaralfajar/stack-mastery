import { LESSON_INDEX } from '../../data/manifest.ts';
import { h } from '../../lib/dom.ts';
import { GOALS, getGoalConfig, prioritizeTracks } from '../../lib/goals.ts';
import { getLevels, t as T } from '../../lib/i18n.ts';
import { ico } from '../../lib/icons.ts';
import { bar, dots, href, lessonHref, ring, section } from '../../lib/ui.ts';
import { dueCountIndex, masteredCountIndex, overallPctIndex, trackPctIndex } from '../../lib/progress.ts';
import { S, interviewReadiness, key, notifyStateChange, peek, save, score, streak } from '../../lib/state.ts';
import type { CatalogLesson, CatalogTrack, LearnerGoal, LevelIndex, TrackCatalog } from '../../lib/types.ts';

// `catalog` is the page's pre-rendered track list ({ tracks: [{ id, name, tagline, lessons: [{ id, title, level }] }] }),
// so the dashboard never loads lesson prose; progress comes from the manifest.
export function dashboard(catalog: TrackCatalog): HTMLDivElement {
  const wrap = h('div', { class: 'page' });

  const render = (focusGoalId: string | null = null): void => {
    const tracks = catalog.tracks;
    const levels = getLevels();
    const goal = S.onboarding?.goal || null;
    const goalCfg = getGoalConfig(goal);
    const prioritized = prioritizeTracks(tracks, goal);
    const priorityRank = new Map(prioritized.map((entry, idx) => [entry.track.id, idx]));
    const orderedTracks = prioritized.map((entry) => entry.track);

    const mastered = masteredCountIndex();
    const overall = overallPctIndex();
    const pct = (t: CatalogTrack, lvl?: LevelIndex): number => trackPctIndex(t.id, lvl);
    const started = orderedTracks.filter((t) =>
      t.lessons.some((l) => score(key(t, l)) > 0 || peek(key(t, l)).read || peek(key(t, l)).quiz || peek(key(t, l)).teach),
    );
    const next = (started.length ? started : orderedTracks.slice(0, 1))
      .map((t) => ({ t, l: t.lessons.find((l) => score(key(t, l)) < 3) }))
      .filter((x): x is { t: CatalogTrack; l: CatalogLesson } => Boolean(x.l))
      .sort(
        (x, y) =>
          x.l.level - y.l.level ||
          (priorityRank.get(x.t.id) ?? 99) - (priorityRank.get(y.t.id) ?? 99) ||
          pct(x.t) - pct(y.t),
      );
    const readyPct = interviewReadiness();
    const stat = (n: number, label: string) => h('div', { class: 'stat' }, h('b', {}, n), h('span', {}, label));

    const setGoal = (nextGoal: LearnerGoal | null): void => {
      S.onboarding = nextGoal ? { ...S.onboarding, goal: nextGoal } : {};
      save();
      notifyStateChange('study');
      render(nextGoal || 'clear');
    };

    const goalSection = section(
      'Your learning goal',
      h(
        'div',
        { class: 'goal-picker', 'data-goal-picker': '' },
        h(
          'div',
          { class: 'goal-opts', role: 'group', 'aria-label': 'Choose your learning goal' },
          GOALS.map((g) =>
            h(
              'button',
              {
                type: 'button',
                class: 'goal-btn' + (goal === g.id ? ' on' : ''),
                'data-goal': g.id,
                'aria-pressed': String(goal === g.id),
                onclick: () => setGoal(g.id),
              },
              T(g.label),
            ),
          ),
          goal
            ? h(
                'button',
                {
                  type: 'button',
                  class: 'goal-btn ghost',
                  'data-goal-clear': '',
                  onclick: () => setGoal(null),
                },
                'Clear goal',
              )
            : null,
        ),
        h(
          'p',
          { class: 'muted goal-summary', 'aria-live': 'polite' },
          goalCfg
            ? `${T(goalCfg.label)}: ${T(goalCfg.tagline)}`
            : 'Pick a goal to prioritize matching tracks first. Every track stays available.',
        ),
      ),
    );

    const interviewSection = section(
      'Get hired',
      h(
        'a',
        {
          class: 'card go' + (goalCfg?.elevateInterview ? ' goal-rec' : ''),
          href: href('/interview/'),
          'data-interview-cta': '',
        },
        ico('interview', 'card-ico'),
        goalCfg?.elevateInterview ? h('span', { class: 'chip goal-badge' }, 'Priority for Interview Crunch') : null,
        h('span', { class: 'card-k' }, `${T('Interview readiness')} ${readyPct}%`),
        h('strong', {}, 'Interview preparation'),
        h(
          'p',
          {},
          'Auto-judged coding problems, system design cases, a behavioral story bank, rapid-fire stack questions and timed mock interviews with a hiring rubric.',
        ),
        bar(readyPct, 'Interview readiness'),
      ),
    );

    const tracksSection = section(
      'Tracks',
      h(
        'div',
        { class: 'grid', 'data-track-grid': '' },
        prioritized.map(({ track: t, recommended }) =>
          h(
            'a',
            {
              class: 'card track-card' + (recommended ? ' goal-rec' : ''),
              href: href(`/track/${t.id}/`),
              style: { '--tc': `var(--${t.id})` },
              'data-track-card': t.id,
            },
            ico(t.id, 'card-ico'),
            recommended ? h('span', { class: 'chip goal-badge' }, 'Recommended for your goal') : null,
            h('strong', {}, t.name),
            h('p', {}, t.tagline),
            h('div', { class: 'lvls' }, levels.map((n, i) => h('div', {}, h('span', {}, n), bar(pct(t, i as LevelIndex), n)))),
          ),
        ),
      ),
    );

    const dashBlocks: Node[] = [
      h(
        'header',
        { class: 'hero' },
        h(
          'div',
          {},
          h('p', { class: 'eyebrow' }, 'Beginner → Expert → Teacher'),
          h('h1', {}, 'Learn it. Prove it. Teach it.'),
          h(
            'p',
            { class: 'lede' },
            'Ten self-paced tracks cover C#, ASP.NET Core, Go, SQL, CSS with Tailwind, TypeScript with React, Angular, Dart with Flutter, System Design, and CS fundamentals. A lesson counts as finished once you can teach it.',
          ),
          overall === 0
            ? h(
                'div',
                { class: 'actions' },
                h('a', { class: 'btn', href: href('/start/') }, 'New here? Set up your machine first →'),
                h('a', { class: 'btn ghost', href: href('/lab/journey/') }, 'See how one click travels through the whole stack →'),
              )
            : null,
        ),
        ring(overall),
      ),
      h(
        'div',
        { class: 'stats' },
        stat(streak(), 'day streak'),
        stat(dueCountIndex(), 'cards due'),
        stat(mastered, 'lessons mastered'),
        stat(LESSON_INDEX.length, 'lessons total'),
      ),
      goalSection,
      ...(next.length
        ? [
            section(
              started.length ? 'Continue where you left off' : 'Recommended first lesson',
              h(
                'div',
                { class: 'grid', 'data-next-grid': '' },
                next.map(({ t, l }) =>
                  h(
                    'a',
                    { class: 'card go', href: lessonHref(t, l), style: { '--tc': `var(--${t.id})` } },
                    ico(t.id, 'card-ico'),
                    h('span', { class: 'card-k' }, t.name + ' · ' + levels[l.level]),
                    h('strong', {}, l.title),
                    dots(key(t, l)),
                  ),
                ),
              ),
            ),
          ]
        : []),
      ...(goalCfg?.elevateInterview ? [interviewSection] : []),
      tracksSection,
      ...(!goalCfg?.elevateInterview ? [interviewSection] : []),
      section(
        'How a lesson works',
        h(
          'ol',
          { class: 'steps' },
          h('li', {}, h('b', {}, 'Learn'), ': read the key ideas, study the code, and play with the visualization.'),
          h(
            'li',
            {},
            h('b', {}, 'Check'),
            ': answer the quiz questions. Missed ones enter flashcard review immediately, and marking a lesson learned adds the rest.',
          ),
          h(
            'li',
            {},
            h('b', {}, 'Teach'),
            ": write how you'd explain this to a beginner, then score yourself with the rubric.",
          ),
        ),
      ),
      section(
        'Suggested order',
        h('p', {}, 'Pick one backend track and one frontend track (or follow your chosen goal above) and advance level by level instead of trying to learn all ten at once.'),
        h(
          'ol',
          { class: 'steps' },
          h(
            'li',
            {},
            h('b', {}, 'Beginner: '),
            'CS Fundamentals + SQL alongside your chosen backend (C# + ASP.NET Core, or Go) and frontend (CSS + React, Angular, or Flutter), then build Capstone 1.',
          ),
          h(
            'li',
            {},
            h('b', {}, 'Intermediate: '),
            'continue your main tracks plus System Design, then build Capstone 2 as a connected full-stack app.',
          ),
          h(
            'li',
            {},
            h('b', {}, 'Advanced and Expert: '),
            "follow whichever capstone requirement you can't explain yet.",
          ),
          h(
            'li',
            {},
            h('b', {}, 'Alongside, from Intermediate on: '),
            'the eight-week interview plan. Steady weekly practice beats cramming.',
          ),
        ),
        h('p', {}, h('a', { href: href('/lab/journey/') }, 'See how one click travels through the whole stack →')),
      ),
      section(
        'Take a breather',
        h(
          'a',
          { class: 'card go', href: href('/break/'), style: { '--tc': 'var(--csharp)' } },
          ico('break', 'card-ico'),
          h('span', { class: 'card-k' }, T('Frieren’s Grimoire Sanctuary')),
          h('strong', {}, T('Break room: Field of Flowers Magic')),
          h(
            'p',
            {},
            T(
              'Step into a living alpine meadow. Cast Flamme’s flower-blooming spell, weave mana sigils, summon glowing butterflies, and shift the sky from sunlit breeze to blue-moon aurora.',
            ),
          ),
        ),
      ),
    ];
    wrap.replaceChildren(...dashBlocks);

    if (focusGoalId) {
      const target =
        focusGoalId === 'clear'
          ? wrap.querySelector<HTMLButtonElement>('[data-goal]')
          : wrap.querySelector<HTMLButtonElement>(`[data-goal="${focusGoalId}"]`);
      target?.focus();
    }
  };

  render();
  return wrap;
}
