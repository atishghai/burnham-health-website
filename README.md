# Burnham Health Pharmacy website

- `site/` is the live website. Netlify publishes it automatically on every push to `main`.
- `source/` builds it: copy `source/` to a scratch folder, run `python3 make.py` (output goes to `/home/user/site/dist`), then copy `source/assets/` into `dist/assets/` and replace `site/` with `dist/`.
- Redirects live in `site/_redirects`, headers in `site/_headers`.

Publishing: push to `main` and Netlify deploys automatically.

Commits must be authored as `367883760+atishghai@users.noreply.github.com` (the owner's GitHub account), or Netlify blocks the deploy as an unrecognised contributor.

The repository is public because Netlify's free plan only auto-deploys private repos for verified team members. It holds no secrets: keep it that way.
