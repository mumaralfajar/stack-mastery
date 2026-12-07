// localStorage keys shared by every page. Kept dependency-free so the landing bundle can import it.
export const STORAGE_KEY = 'stackmastery.v1';
export const SQL_KEY = 'stackmastery.sql';
export const INTERVIEW_KEY = 'stackmastery.interview';
export const STUDY_KEY = 'stackmastery.study';
export const LANG_KEY = 'stackmastery.lang'; // stores a raw 'en' or 'id', not JSON
export const PIXEL_KEY = 'stackmastery.pixel'; // stores a raw 'v1' | 'v2' | 'v3', not JSON
