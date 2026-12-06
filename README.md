# Website VertrouwThuis

De website van [vertrouwthuis.nl](https://vertrouwthuis.nl): thuiszorg vanuit Gouda.

- `docs/` is de website zelf. GitHub Pages publiceert deze map; elke wijziging op `main` staat binnen een paar minuten live.
- `tools/make_pages.py` maakt de HTML-pagina's opnieuw (teksten, menu, footer staan daarin). Draai `python3 tools/make_pages.py`.
- `notities/` bevat de DNS-backup van vóór de verhuizing van Hostnet Website Builder (november 2026).

De mail van vertrouwthuis.nl blijft bij Hostnet. Bij Hostnet wijzen alleen de A- en AAAA-records van `vertrouwthuis.nl` en `www` naar GitHub Pages.

Formulieren: vul het adres in bovenaan `docs/assets/js/site.js` (`FORM_ENDPOINT`). Ze gaan via FormSubmit naar info@vertrouwthuis.nl.
