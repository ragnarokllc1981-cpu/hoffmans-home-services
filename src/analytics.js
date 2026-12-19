// Vercel Web Analytics: visitors and page views, no cookies.
import { inject } from '@vercel/analytics';

inject({
  framework: 'vite',
  // Drop the query string so booking ids (?booking=<id>) never reach analytics. Keep utm_* so ad visits can be told apart.
  beforeSend: event => {
    const url = new URL(event.url);
    for (const key of [...url.searchParams.keys()]) if (!key.startsWith('utm_')) url.searchParams.delete(key);
    url.hash = '';
    return { ...event, url: url.toString() };
  },
});
