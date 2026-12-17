# Lighthouse website (design prototype)

Clickable prototype of the Lighthouse store. These are design previews to build the Shopify theme from, not the theme itself.

## Open it
Open `site/index.html` in a browser. Pages link to each other:
- `site/index.html`: home (entry animation, hero, Favourites, Corner Perforation, Habit Cheque, footer)
- `site/pocket-note.html`: Pocket Note product page

## Rebuild
```
python3 src/product_page.py   # builds src/build/pocket-note.raw.html from the photos in assets/
python3 src/link_site.py      # wires the links and writes site/
```
The home page is kept as its built file (`src/build/home.raw.html`) with its template in `src/home.template.html`.

## Assets
- `assets/photos`: graded lifestyle and detail photos
- `assets/product`: cut-out product images (1240 × 1520, one per colour, plus the assorted fan)
- `assets/grade`: the "Lighthouse warm paper" grade (`.cube` LUT for Photoshop/Premiere, and the Python version)

## Design rules
- Fonts: Poppins and Playfair Display (Caveat for handwritten notes)
- No heavily rounded buttons. The notebook shape (square left, rounded right corners) is used for images and the buy box.
- Lighthouse brand only (not the personal brand, no daisies)
