# GEOCubes: AI search visibility for UK trades

## Run it
    pip install -r requirements.txt
    uvicorn app.main:app
Open http://127.0.0.1:8000, create an account, add a business, press **Run demo check**.
Tests: `pip install pytest && python -m pytest -q tests`
Docker: `docker build -t geocubes . && docker run -p 8000:8000 --env-file .env -v geo:/data geocubes`

## Publish to GitHub and Vercel
1. Create an empty private repository at https://github.com/new, choose "uploading an existing file",
   and drag in everything inside this folder. Commit.
2. At https://vercel.com/new import that repository and press Deploy. The first deploy will error until step 3.
3. In the Vercel project: Storage, add Neon (Postgres), choose a London region if offered and connect it.
   Check that `DATABASE_URL` now exists under Settings > Environment Variables.
4. Redeploy. Open the site, create an account and run a demo check.
5. To enable live checks add the API keys as environment variables, redeploy, then run in the Neon SQL editor:
   `UPDATE users SET plan='pro' WHERE email='you@example.com';`

The weekly `manage.py recheck` does not run on Vercel by itself; run it from your own machine with `DATABASE_URL` set.
The sign-in rate limit is per server instance, so also add a Vercel firewall rule for `/api/login` and `/api/register`.

## Going live
1. Set the keys in `.env.example` as environment variables.
2. Put a user on a paid plan: `python manage.py set-plan you@example.com pro`
3. Press **Run live check**. Do one and read the raw answers before selling it: the connectors are
   built from the providers' docs but have never been called with a real key. Model names change; override with
   `OPENAI_MODEL`, `ANTHROPIC_MODEL`, `PERPLEXITY_EFFORT`.
4. Weekly re-checks: schedule `python manage.py recheck` with cron.

## What each platform does
| Platform | How it works here |
|---|---|
| ChatGPT, Claude, Perplexity | Automatic through their APIs (with keys). API answers can differ from the apps. |
| Gemini, AI Overviews, AI Mode, Copilot | Owner pastes what they saw. Gemini's API terms bar storing and analysing Search-grounded results. |
| Google, Bing, Apple, Checkatrade and other listings | Checklist and mismatch detection from what the owner enters. No automatic publishing. |
| WordPress | Generated plugin (syntax checked, not yet tried on a live WordPress site). |
| Wix, Squarespace, Shopify, GoDaddy | Copy-and-paste code with short instructions. Confirm menu names on each platform. |
| Web and mobile | One responsive web app, installable over HTTPS. Not an App Store or Play Store app. |

## Not built yet (needed before charging customers)
- Card payments (for example Stripe). Plan prices in `app/main.py` are placeholders.
- Email verification, password reset, account deletion and data export.
- Privacy notice, terms, cookie/storage notice, data processing agreements, ICO data protection fee check.
- HTTPS hosting, backups, shared rate limiting, a job queue (live checks currently run inside the web request
  and can take minutes), Postgres if you run more than one server.
- Network egress rules for the website checker (it blocks private addresses but not DNS rebinding).
- Google Business Profile API sync (needs Google's approval of your project).

## Rules to keep
- Never promise a ranking or a mention. Nobody controls what an AI answers.
- Google says its AI features need no llms.txt or special markup: sell useful content, accurate listings and real reviews.
- No fake, filtered or undisclosed paid reviews (Digital Markets, Competition and Consumers Act 2024).
- Re-read each API provider's terms on storing and showing results before launch.
