// Google Ads "Phone number tap (website)" conversion (secondary): counts taps on a phone link, not completed calls.
// Skipped on /book/thanks/, where the tag is loaded only to report a paid booking with its price.
const SEND_TO = 'AW-18633192576/x2uuCPDl1tAdEIDp_7RF';
let sent = false;

document.addEventListener('click', e => {
  const link = e.target instanceof Element && e.target.closest('a[href^="tel:"]');
  const { gtag } = /** @type {any} */ (window);
  if (!link || sent || !gtag || location.pathname.startsWith('/book/thanks')) return;
  sent = true;
  // page_location without the query string, so a booking id (?booking=<id>) is not sent with the tap
  gtag('event', 'conversion', { send_to: SEND_TO, page_location: location.origin + location.pathname });
});
