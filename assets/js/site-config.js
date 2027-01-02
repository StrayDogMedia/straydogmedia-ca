/* ============================================================
   Stray Dog Media — site settings, in one place.

   LEAD_ENDPOINT  Where the quote form posts. Today: the existing
                  SDM Formspree form (delivers to
                  straydogmedia.ca@gmail.com). When the n8n intake
                  workflow is built and tested, put its production
                  webhook URL here; the form sends the same fields
                  either way (see README, "Quote form").
   GA4_ID         Google Analytics 4 measurement ID (G-XXXXXXXXXX).
                  Empty = no analytics at all. Analytics only loads
                  after a visitor accepts the consent notice.
   ============================================================ */
window.SDM_CONFIG = {
  LEAD_ENDPOINT: 'https://formspree.io/f/xqerjgop',
  GA4_ID: ''
};
