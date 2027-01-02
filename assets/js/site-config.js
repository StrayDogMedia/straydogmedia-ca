/* ============================================================
   Stray Dog Media — site settings, in one place.

   LEAD_ENDPOINT  Where the quote form posts. Today: the existing
                  SDM Formspree form (delivers to
                  straydogmedia.ca@gmail.com). When the n8n intake
                  workflow is built and tested, put its production
                  webhook URL here; the form sends the same fields
                  either way (see README, "Quote form").
   GA4_ID         Google Analytics 4 measurement ID (G-XXXXXXXXXX) for
                  straydogmedia.ca. Empty = no analytics at all. Loads
                  only on straydogmedia.ca, and only after a visitor
                  accepts the consent notice. Never use strAI's ID.
   INTAKE_URL     Empty = off. Set to 'https://seneca.strai.ca/webhook/sdm-lead' once
                  the n8n "SDM — Website lead intake" workflow is active:
                  each request is also filed in Notion and acknowledged.
   FUNDING_URL    Empty = funding buttons open the quote form with
                  funding ticked. After strAI releases its funding
                  questionnaire (and its handoff is verified), set e.g.
                  'https://strai.ca/?source=sdm&service={service}&lang={lang}#financement'.
   ============================================================ */
window.SDM_CONFIG = {
  LEAD_ENDPOINT: 'https://formspree.io/f/xqerjgop',
  GA4_ID: 'G-QN2YMKL3X2',
  FUNDING_URL: '',
  INTAKE_URL: 'https://seneca.strai.ca/webhook/sdm-lead'
};
