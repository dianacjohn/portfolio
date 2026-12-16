# Diana John's portfolio

Source for [dianacjohn.github.io/portfolio](https://dianacjohn.github.io/portfolio/), a portfolio site built as a docs-as-code pipeline with Docusaurus and GitHub Actions.

## What's in this repository

| Path | Contents |
|---|---|
| `src/pages/` | Site pages: About, Resume, Portfolio, How I built this, and Troubleshooting |
| `blog/` | Blog posts |
| `static/` | Files served as they are, such as the resume PDF |
| `docusaurus.config.js` | Site settings, navigation bar, and footer |
| `.github/workflows/` | The checks that run on pull requests, and the deployment workflow |
| `.github/styles/` | Custom Vale rules and the project vocabulary |

## How the pipeline works

1. Every change starts on a branch and goes through a pull request.
2. On each pull request, GitHub Actions runs three checks:
   - **Vale** checks style against the Google developer documentation style guide, plus a custom rule for telecom terms (`Portfolio.Telecom5G`) and a project vocabulary. Blog posts and first-person pages are checked for errors only.
   - **codespell** checks spelling.
   - **Lychee** checks for broken links.
3. A ruleset on `main` blocks force pushes and branch deletion.
4. After a pull request is merged, the site is published to GitHub Pages by running the **Deploy to GitHub Pages** workflow by hand.

## Build the site locally

Requires Node.js 20 or later.

```bash
npm install
npm start
npm run build
```

`npm start` runs a local preview at `http://localhost:3000/portfolio/`, and `npm run build` creates the production site in `build/`.

## License

MIT. See [LICENSE](LICENSE).