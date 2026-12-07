import { existsSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'bun:test';
import { PIXEL_PACK } from '../src/data/pixel-manifest.ts';
import { isPixelEnabled, parsePixelQuery } from '../src/lib/pixel-state.ts';

const ROOT = fileURLToPath(new URL('..', import.meta.url));
const PIXEL_DIR = join(ROOT, 'public', 'assets', 'pixel');

interface ManifestEntry {
  png: string;
  svg?: string;
  width: number;
  height: number;
  frames: number;
}

interface PixelManifest {
  schemaVersion: number;
  id: string;
  assets: Record<string, ManifestEntry>;
}

function readPngDimensions(filePath: string): [number, number] | null {
  const buf = readFileSync(filePath);
  if (buf.length < 24) return null;
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  for (let i = 0; i < sig.length; i++) {
    if (buf[i] !== sig[i]) return null;
  }
  return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
}

describe('pixel asset pack & manifest', () => {
  const manifest = JSON.parse(readFileSync(join(PIXEL_DIR, 'manifest.json'), 'utf8')) as PixelManifest;

  it('stores Cyber-Blueprint assets directly under public/assets/pixel without v1/v2/v3 subdirectories', () => {
    expect(manifest.schemaVersion).toBe(2);
    expect(manifest.id).toBe(PIXEL_PACK.id);
    expect(existsSync(join(PIXEL_DIR, 'v1'))).toBe(false);
    expect(existsSync(join(PIXEL_DIR, 'v2'))).toBe(false);
    expect(existsSync(join(PIXEL_DIR, 'v3'))).toBe(false);
    expect(Object.keys(manifest.assets).length).toBe(PIXEL_PACK.assetCount);
  });

  it('matches PNG IHDR dimensions and crispEdges SVGs on disk for every manifest entry', () => {
    for (const [, entry] of Object.entries(manifest.assets)) {
      const pngPath = join(PIXEL_DIR, entry.png);
      expect(statSync(pngPath).isFile()).toBe(true);
      expect(readPngDimensions(pngPath)).toEqual([entry.width, entry.height]);
      if (entry.svg) {
        const svgPath = join(PIXEL_DIR, entry.svg);
        expect(statSync(svgPath).isFile()).toBe(true);
        const svgText = readFileSync(svgPath, 'utf8');
        expect(svgText).toContain('shape-rendering="crispEdges"');
      }
    }
  });
});

describe('pixel-state pure helpers', () => {
  it('defaults to enabled when localStorage is unavailable or unset', () => {
    expect(isPixelEnabled()).toBe(true);
  });

  it('parsePixelQuery normalizes on and off values safely', () => {
    expect(parsePixelQuery('?pixel=on')).toBe(true);
    expect(parsePixelQuery('?pixel=v1')).toBe(true);
    expect(parsePixelQuery('?pixel=off')).toBe(false);
    expect(parsePixelQuery('?pixel=default')).toBe(false);
    expect(parsePixelQuery('?pixel=none')).toBe(false);
    expect(parsePixelQuery('?pixel=v2')).toBeNull();
    expect(parsePixelQuery('')).toBeNull();
  });
});
