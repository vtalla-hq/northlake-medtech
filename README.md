# Northlake MedTech Commons

A one-page static site for a **fictional** medical technology hub, built as the Audacity North AI-Led Software Engineer Intern trial task. It splits the hub into two columns, "Operating today" and "In development". Each item says how we know it runs, or what is still missing.

Plain HTML and CSS: no framework, no build step, no JavaScript.

- `index.html`: all the content
- `style.css`: all the styling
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
