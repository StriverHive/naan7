# Naan 7 — QR menu (French / English)

The digital menu customers open by scanning the QR code on the tables at Naan 7, 44 rue Paris, 91100 Corbeil-Essonnes. It opens in French and has a Français / English switch. Built for iPhone first, Android second.

| Path | What it is |
|---|---|
| `public/index.html` | **The live menu.** One self-contained file: photos, logo and fonts are embedded. |
| `public/og-image.jpg` | Preview picture for when the link is shared on WhatsApp / Facebook. |
| `render.yaml` | Render settings for the static site. |
| `source/` | Editable menu template, photos and `build.py`, for price or text changes. |
| `print/make_table_card.py` | Makes the printable table card and QR code for the menu's address. |

## Hosting on Render

Either:

- **Render → New → Blueprint →** pick this repository. Render reads `render.yaml` and creates the static site `naan7-menu`.
- **or Render → New → Static Site →** pick this repository, branch `main`, Build Command `echo "No build step"`, Publish Directory `public`.

Every push to `main` redeploys the site automatically. To use your own domain (for example `menu.yourdomain.com`), add it on the site's **Settings → Custom Domains** page and create the DNS record Render shows.

Serve `public/index.html` byte-for-byte: don't minify or reformat it. It makes no external requests (the only outside link is the Google Maps "Itinéraire / Directions" button).

## QR code and table card

Make these only once the final address is decided, because printed QR codes can't be changed.

```bash
pip install "qrcode[pil]" pillow
python print/make_table_card.py https://<final-address>
```

This writes `print/table-card.png` (A6 at 300 dpi, ready to print) and `print/menu-qr.png`. Scan the result with a phone before printing many copies.

## Changing prices or text

1. Edit `source/menu-template.html`. Dishes, prices and translations are in the `<script>` near the bottom:
   - `S`: sections, dishes, descriptions and prices (French)
   - `T`: tacos sizes and extras
   - `EN`: English translations, keyed by the exact French text. Update the matching entry when you change a French text.
2. Run `python source/build.py`. It rebuilds `public/index.html`.
3. Commit and push. Render redeploys, and the QR code stays the same.

The address is in the template (header, footer, Google Maps link, description) and in `print/make_table_card.py` (`ADDRESS`).

## Still to confirm

- Address spelling: "44 rue Paris" or "44 rue de Paris".
- Delivery: the menu shows "Livraison / Delivery". Remove it if the restaurant doesn't deliver.
- Not on the menu yet: opening hours, the sauce list, and the French legal mentions (prices "taxes et service compris", written allergen information, meat origin, free tap water).
