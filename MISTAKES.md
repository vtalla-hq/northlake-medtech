# Mistakes log

Every real mistake made while building this site, how it was caught, and the fix. Entries were added as they happened.

- **Who** made the mistake: **Claude** (Claude Code, which wrote the code and copy) or **Variant** (the AI design tool used for the first draft).
- **I** am Vishrut, who directed and reviewed the build. "Claude's script" means a check Claude wrote and ran.
- Numbers are measured, not estimated. Variant's colours come from its screenshot pixels (I had no code export), so those ratios are only as exact as the screenshot.

| # | Who | What went wrong | How it was caught | Fix |
|---|---|---|---|---|
| 1 | Variant | Dropped the status badge and the evidence/gap line the design prompt asked for on every card. | Claude compared the screenshot against the prompt, line by line. | Added both to all six cards. |
| 2 | Variant | "FDA 510(k) clearances and international CE mark" on a Canadian hub, with no source. | Claude read the copy against the posting: Health Canada, not FDA, and every real fact needs a source. | One Health Canada line, linked to Health Canada's guidance page. |
| 3 | Variant | Invented claims: a "fully certified" lab, "capital partners", and a "© 2024 Northlake Research Collective" footer. | Same read by Claude: no sources, and the posting bans unsourced certifications and dates. | Removed. The footer now only says the hub is fictional. |
| 4 | Variant | "Launching a direct integration pathway" makes the hospital pilot sound underway. | Claude checked every In-development card for wording that implies it's live. | "A planned route…" plus an "In development, not open" status. |
| 5 | Variant | In-development text in light grey italics: 2.63:1 and 2.80:1, subtitle 3.20:1 (AA needs 4.5:1). | Claude's script sampled the screenshot pixels and computed WCAG ratios. | No italics. Secondary text is #475569: 7.58:1 on white, 7.24:1 on grey. |
| 6 | Claude | Guessed a Health Canada URL for the licence link. It returned 404. | Claude opened it in a browser before using it. | Found the real page and confirmed the Class II–IV sentence on it. |
| 7 | Claude | Dashed card border #98a2b3 at 2.40:1 (non-text UI needs 3:1). | Claude's contrast script over every colour pair. | Changed to #667085 (4.64:1). That border was later dropped in #11. |
| 8 | Claude | First preview opened index.html from disk and the stylesheet didn't load. | The preview screenshot came out unstyled. | Served the folder over local HTTP for every later check. |
| 9 | Claude | Headless Edge can't render 375px wide, so the first "mobile" screenshot was wrong. | In a real 375px viewport the page width was 375, with no sideways scroll. | Re-shot inside a 375px iframe. |
| 10 | Claude | Deployed without noticing Netlify makes new projects private; the screen said "Online, privately". | Claude's curl of the live URL got 401 and a login page. | Set the project to Public. Live returns 200; check.py now tests this. |
| 11 | Claude | Rebuilt the page in its own style instead of the Variant design I picked ("Hub 5"). | I compared the deployed site with my chosen design. | Matched Hub 5's layout, icons and labels; colours re-checked (lowest text 5.48:1). |
| 12 | Variant | Hub 5 added "BSL-2 certified", "FDA submissions", "Target launch: Q3 2025" and "Phase 2 implementation". | Claude read Hub 5 against the posting: no unsourced certifications or dates, no launch or phase badges. | All four stripped in the #11 rebuild. Only Hub 5's visual design was kept. |
| 13 | Claude | First version of check.py reported the real Health Canada source as broken (timed out). | The page loaded in a browser and in plain curl, so the checker was wrong. | Fetch with curl. canada.ca stalls Python and unknown user agents. |
| 14 | Claude | Netlify's "Powered by Netlify" badge covered the last card's text at 375px. Only the desktop live page had been checked. | I spotted it while reviewing the live site. | Can't hide it on the free plan, so the footer has room below for the badge. |
| 15 | Claude | "How we know" lines read as real evidence for a made-up hub. | I flagged it in review: a reviewer who checks sources would poke at it. | Relabelled "Operating means:", so it reads as part of the scenario. |
| 16 | Claude | check.py had no retries, so one transient GitHub 503 turned CI red although every link was fine. | The GitHub Actions run failed; the same link returned 200 locally. | curl now retries up to 3 times before reporting a link as broken. |

## Checks run

- **Contrast:** `check.py` tests every colour pair in style.css on every push. The lowest text pair is 5.48:1.
- **Content rules:** `check.py` also fails on banned claims, a broken link, a missing status line, a private live site, or a source page that changes. It caught every one of these when planted in a test copy.
- **Lighthouse** (live site, mobile and desktop): 100 Performance, 100 Accessibility, 100 Best Practices, 100 SEO.
- **Phone:** I opened the live site on my own phone and scrolled the whole page; the layout looked fine.
