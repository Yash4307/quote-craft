# QuoteCraft

A zero-dependency, browser-only proposal generator for freelancers. It is designed as a free lead magnet with a paid call-to-action.

## Make it earn

1. Create the included **Freelance Proposal Starter Pack** as a $10 Gumroad digital product. Ready-to-paste listing copy and the downloadable pack are in [`product/`](product/).
2. Copy its product URL.
3. Open the deployed site, select **Set checkout link** in the footer, and paste the URL. The setting is kept in that browser. For a permanent public link, replace `https://gumroad.com` in `index.html` with your product URL before deploying.
4. Share the tool in freelancer communities, LinkedIn posts, and short-form tutorials. The free generator gets attention; the template pack or service is what earns.

## Deploy for free

### Cloudflare Pages

Create a GitHub repository containing these files. In Cloudflare Pages, choose **Create a project → Connect to Git**, select the repository, and use these settings:

- Framework preset: `None`
- Build command: leave blank
- Build output directory: `/`

### GitHub Pages

Push this folder to a GitHub repository. In **Settings → Pages**, select **Deploy from a branch**, choose `main` and `/ (root)`, then save.

No server, database, API key, or paid service is required. The generator runs entirely in the visitor’s browser.
