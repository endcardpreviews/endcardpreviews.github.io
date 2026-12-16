# Endcard preview review kit

Adds client comments and a **Review complete** button to any endcard `qa_preview.html`.
The button posts in that client's ops channel, tagging the people on its row.

## How it fits together

- **Preview page:** endcardpreviews.github.io/&lt;slug&gt;/, one per batch. Built by `add_review.py`.
- **Comments + client list:** the "Endcard preview comments" Google Sheet, with one tab for comments, one for clients, and one review log.
- **Script:** the Apps Script attached to that Sheet (`comments_backend.gs`). It saves comments and posts to Slack.
- **Slack bot:** "Endcard previews", with one bot token for every client. The token is saved in the script's properties as `SLACK_BOT_TOKEN`.

## Quick start: publish a batch

1. Download this `_tools` folder: on github.com, open each file → **Download raw file**. Keep `add_review.py` and `review_layer.html` in the same folder.
2. In Terminal, run the command below on the batch's `qa_preview.html`, the original one from the build, not a page that already has comments:
   - **Update an existing link**, keeping its comments, ie - Prose:
     ```bash
     python3 add_review.py "path/to/qa_preview.html" --brand prose --label "Prose personas · new GWP (2 free gifts)" --date "Dec 16, 2026" --slug prose-gwp-k61tuv7t
     ```
   - **New batch / new link:** leave out `--slug`, and the script makes a random one.
3. The script writes `<slug>/index.html` next to itself and prints the link.
4. Upload it to GitHub: on github.com, open this repo → open the slug folder (or go to `/upload/main/<slug>` for a new one) → **Add file → Upload files**. Drop in `index.html` and click **Commit changes**.
5. The link updates in about 1–2 minutes. Add `?v=2` to the end of the link if your browser still shows the old copy.

**Comments carry over** when you reuse a slug, since they're saved by link + card file name. Keep card file names the same between rounds. Each pin sits at the same spot on the card, so a revised layout can move what it points at. Resolve comments you've fixed on the page.

## New batch for an existing client

```bash
python3 add_review.py ~/Downloads/<Brand>/<batch>/qa_preview.html --brand wayfair --label "Wayfair holiday sale"
```

Upload the `<slug>/index.html` it writes to the endcardpreviews.github.io repo. GitHub → Add file → Upload files, into a folder named for the slug.
To update a batch and keep its link and comments, re-run with `--slug <existing-slug>`.

## New client (one time)

1. Add a row to the **Clients** tab: brand key (lowercase, ie - `wayfair`), ops channel, channel ID, and the people to tag.
   Leave "tag" blank to tag Emily + Jiyue.
2. In that ops channel in Slack, type `/invite @Endcard previews`.

That's all. The bot can only post in channels it has been invited to.

## One-time Slack setup (already done once, kept here for reference)

1. api.slack.com/apps → Create New App → From a manifest → AppLovin workspace → paste `slack_app_manifest.yml`.
2. Install to Workspace. An admin may need to approve it.
3. Copy the **Bot User OAuth Token** (starts with `xoxb-`) from **OAuth & Permissions**.
4. Apps Script → Project Settings → Script Properties → add `SLACK_BOT_TOKEN` = that token.
