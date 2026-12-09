# lemanuia-site

The Le Manuia website. Plain HTML — no build step, no npm install, nothing to
compile. What is in this folder is exactly what gets served.

It is hosted on Vercel, which redeploys automatically whenever a change lands
on the `main` branch. Editing a file here and committing it is all it takes;
lemanuia.org updates a minute or so later. Work committed to any other branch
will not appear on the live site until it reaches `main`.

---

## The files

| File | What it is |
|---|---|
| `index.html` | **The site.** Everything visitors see at lemanuia.org. |
| `site.html` | A small redirect. The site used to live at this address behind a password page; this sends old links to the right place. Safe to delete once nobody is likely to have the old link. |
| `robots.txt` | Tells search engines they may index the site. |
| `share-card.png` | The picture that shows up when someone pastes a link to the site into email, a text message, Slack or Facebook. |
| `build-card.py` | Redraws `share-card.png`. Only needed if the logo changes — see below. |
| `assets/le-manuia-*.svg` | Outlined turtle and name artwork. The header and footer use the [cream horizontal logo](assets/le-manuia-horizontal-cream.svg). Use the [Lagoon turtle](assets/le-manuia-symbol-lagoon.svg) on light backgrounds and the [cream turtle](assets/le-manuia-symbol-cream.svg) on dark backgrounds. |
| `logo-cream.png`, `symbol-lagoon.png` | Transparent downloads retained at their original URLs for partners. |
| `favicon.png`, `favicon.ico`, `assets/apple-touch-icon.png` | Turtle icons for browser tabs and home screens. |

## Editing the site

1. Open `index.html` here on GitHub.
2. Click the pencil icon.
3. Make your change and commit it.

The site updates in a minute or two. Nothing else needs doing.

## The share picture

`share-card.png` is what email, iMessage, Slack, Facebook and LinkedIn show
when someone pastes a link to the site. It shows the cream logo on Night
Lagoon with a Sun Gold rule.

You only need to touch it if the logo changes. Then, with Python and Pillow
installed (`pip install Pillow`):

```
python3 build-card.py
```

That redraws the card from `logo-cream.png` and `symbol-lagoon.png` and
overwrites `share-card.png`. Commit the new file.

One catch worth knowing: the pages point at the card by its full web address,
`https://www.lemanuia.org/share-card.png`, because Facebook and the rest fetch it
from their own servers and a short path like `share-card.png` means nothing to
them. If the site ever moves to a different domain, those addresses have to
move with it — they are in the `og:image` and `og:url` lines near the top of
`index.html`.

Link previews are cached hard by every one of these services. If you change the
card and an old one keeps appearing, that is their cache, not your site.
