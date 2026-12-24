# QuoteCraft

A zero-dependency, browser-only proposal generator for freelancers. It is designed as a free lead magnet with a paid call-to-action.

## Make it earn

1. Create the included **Freelance Proposal Starter Pack** as a $10 Gumroad digital product. Ready-to-paste listing copy and the downloadable pack are in [`product/`](product/).
2. Copy its product URL.
3. The QuoteCraft `$10 Starter Pack` button is permanently configured in `index.html` with the Gumroad checkout URL: `https://cloudkeeper83.gumroad.com/l/freelance-proposal-starter-pack`. The footer **Set checkout link** control may still override the link in the current browser.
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
