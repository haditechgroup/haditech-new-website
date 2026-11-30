/**
 * Public frontend environment configuration for HadiTech Pte Ltd.
 *
 * Populate these values at build/deploy time (e.g. via Vite `import.meta.env`
 * or GitHub Actions environment replacement) when official social URLs are ready.
 *
 * SECURITY NOTICE:
 * Never place private API keys, database credentials, tokens, or secrets here.
 * All VITE_* variables are publicly visible in the browser bundle.
 */
window.__HADITECH_ENV__ = window.__HADITECH_ENV__ || {
  VITE_FACEBOOK_URL: '',
  VITE_LINKEDIN_URL: '',
  VITE_INSTAGRAM_URL: '',
  VITE_TIKTOK_URL: ''
};
