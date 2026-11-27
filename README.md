# Northlake MedTech Commons

A one-page static site for a **fictional** medical technology hub, built as the Audacity North AI-Led Software Engineer Intern trial task. It splits the hub into two columns, "Operating today" and "In development". Each item says how we know it runs, or what is still missing.

Plain HTML and CSS: no framework, no build step, no JavaScript.

- `index.html`: all the content
- `style.css`: all the styling
- `check.py`: automatic checks built from the mistakes log (see below)
- `MISTAKES.md`: every mistake the AI (Claude Code) or the design tool (Variant) made while building this, how it was caught, and the fix

## Run locally

```sh
python -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` directly also works in a normal browser.

## Deploy

Hosted on Netlify, linked to this GitHub repo. Every push to `main` redeploys automatically. Settings: no build command, publish directory is the repo root, project visibility set to Public (Netlify defaults new projects to private).

Netlify's free plan injects a small script that shows a "Powered by Netlify" badge; it can't be turned off without a paid plan. The site's own code has no JavaScript.

## Edit

- **Change or add an item:** copy a `<li class="card">` block in `index.html`. Operating items use `class="card"` with `badge live`; In-development items use `class="card planned"` with `badge dev`, and must keep the "not open" badge text.
- **Content rules:** no invented stats, dates, certifications or testimonials. Any real-world fact needs a link to its source.
- **Colours:** all colours live as variables at the top of `style.css`. Check any new text colour against its background for at least 4.5:1 contrast (3:1 for borders and icons).

## Checks

```sh
python check.py
```

Standard library plus `curl`. GitHub Actions runs it on every push and once a week. Each check exists because the AI got that thing wrong once while building this (the numbers refer to MISTAKES.md):

- **Contrast:** every text colour pair in `style.css` meets WCAG AA, 4.5:1 for text and 3:1 for the logo mark and icons (#5, #7).
- **Banned claims:** fails on FDA / 510(k) / CE mark, "certified", "launch", "phase", dates and percentages in the visible text (#2, #3, #4, #12).
- **Cards:** exactly 3 Operating and 3 In-development cards. Each one has its "Operating means" or "What's still missing" line, and every In-development card says "not open" (#1, #4).
- **Links:** local files exist, web links load, and the live site isn't behind Netlify's login (#6, #10). The Health Canada source must still contain the sentence the page relies on.
- **Footer count:** the number of mistakes claimed in the footer matches MISTAKES.md.

It can't check everything. Whether a new real-world fact has a source, and whether the page matches the chosen design (#11), still need a human read.
