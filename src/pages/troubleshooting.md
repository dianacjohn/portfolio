# Troubleshooting

Issues hit while building this site, and how they were resolved. Grouped by stage, in the order they happened.

## Setting up the folders and the Git repo

### Two folders with the same name
- **Symptom:** The project folder had no `.git`. The repo was actually one level down, in a folder with the same name (`portfolio\portfolio`).
- **Cause:** GitHub Desktop clones a repo into a new subfolder named after the repo. Cloning into an existing folder called `portfolio` created `portfolio\portfolio`.
- **Fix:** Work in the folder that contains `.git`. To check, open `.git\config` and confirm that `remote "origin"` points to `https://github.com/dianacjohn/portfolio.git`. To avoid confusion, the parent folder was later renamed to `projects`, so the repo is now `C:\GitHub\projects\portfolio`.

### `.git` isn't visible in File Explorer
- **Cause:** Windows hides folders whose names start with a dot.
- **Fix:** In File Explorer, choose **View → Show → Hidden items**. In a terminal, `ls -Force` lists hidden items. Never move, rename or delete `.git`, because it holds the repo's history and its link to GitHub.

### Deleted the repo folder by accident
- **Symptom:** The inner `portfolio` folder, including `.git`, was deleted.
- **Fix, option 1:** Open the Recycle Bin, find the folder (its **Original Location** column shows where it came from), then right-click → **Restore**. Don't empty the Recycle Bin first.
- **Fix, option 2:** Press **Ctrl+Z** in the same File Explorer window right after deleting.
- **Fix, option 3 (used):** Clone the repo again from GitHub. Nothing had been committed, so nothing was lost.

### An empty GitHub repo has no "Code → Clone" button
- **Symptom:** The repo page on GitHub.com shows a "Quick setup" box and not the usual green **Code** button.
- **Cause:** GitHub shows that page until the first push.
- **Fix:** Click **Set up in GitHub Desktop**, then set **Local path** to the folder you want, and click **Clone**. Ignore the command-line instructions further down the page, because GitHub Desktop does those steps with buttons.

### Renaming the parent folder
- **Watch out:** Windows won't rename a folder that a terminal or app is using. Close terminals that are open in it first, and if needed close the Claude app, rename, then reopen it.
- **Note:** A Claude Code session is tied to its folder path. After renaming, start a new session in the new folder.

### `git` is not recognized in PowerShell
- **Symptom:** `git : The term 'git' is not recognized as the name of a cmdlet...`
- **Cause:** GitHub Desktop bundles its own Git and doesn't put it on the system `PATH`.
- **Fix:** Not needed for this project, because commits and pushes go through GitHub Desktop. To use Git on the command line, install Git for Windows.

## Creating the site (Docusaurus classic, JavaScript)

### `create-docusaurus` won't use the repo folder
- **Symptom:** The starter kit expects a new folder, but the repo folder already exists because it holds `.git`.
- **Fix:** From the parent folder, run `npx create-docusaurus@latest site-new classic --javascript --package-manager npm`, then move everything from `site-new` into the repo folder.

### The files were copied, not moved
- **Symptom:** After the move, `site-new` still contained all its files.
- **Cause:** **Ctrl+C** (copy) was used and not **Ctrl+X** (cut).
- **Impact:** None for the repo, which has everything it needs. `site-new` is a spare copy, so delete it.
- **Watch out:** `site-new` has its own `docusaurus.config.js` and other files with the same names. Check the editor's title bar or tab to make sure you're editing the copy in the repo.

### `package.json` is still named `site-new`
- **Symptom:** The build output starts with `> site-new@0.0.0 build`.
- **Cause:** The starter kit names the project after the folder it was created in.
- **Fix:** Change `"name": "site-new"` to `"name": "portfolio"` in `package.json`.

### There's no "empty site" option
- **Symptom:** The new site came with tutorial docs, sample blog posts and dinosaur pictures.
- **Cause:** Every Docusaurus template includes sample content.
- **Fix:** Remove it by hand, in the right order: **change the settings first, then delete the files.** For example, turn off the docs plugin (`docs: false`) before deleting the `docs` folder, and remove `import HomepageFeatures` from the homepage before deleting the `components` folder. Deleting a file that something still uses breaks the site.

### A `.claude` folder appeared in the repo
- **Cause:** The Claude app saves this folder's permission settings in `.claude\settings.local.json`.
- **Fix:** Add `.claude/settings.local.json` to `.gitignore` so it's never committed.

### `npm install` reports "25 vulnerabilities (… 15 critical)"
- **Symptom:** After `npm install`, npm reports vulnerabilities and suggests `npm audit fix --force`.
- **Cause:** A handful of small libraries that Docusaurus uses behind the scenes (`tinypool`, `serialize-javascript`, `uuid`, `deepmerge`) have known security problems. npm counts every Docusaurus package that depends on them, so a few real issues show up as 25.
- **Impact:** Low for this site. These libraries run only on your computer while building or previewing. The published site is plain HTML, CSS and JavaScript files that don't include them.
- **Don't run `npm audit fix --force`.** Run `npm audit` to see what it would do: it "fixes" these by **downgrading** Docusaurus from 3.10.2 to the older 3.7.0, which is a breaking change.
- **Fix:** Wait for Docusaurus to release an update with fixed versions, then update with `npm install @docusaurus/core@latest @docusaurus/preset-classic@latest` (keep all `@docusaurus/*` packages on the same version). Re-check with `npm audit` now and then.

### npm warning: install scripts "not yet covered by allowScripts"
- **Symptom:** After `npm install`, npm reports that `core-js` and `@swc/core` have install scripts it didn't run.
- **Impact:** None so far.
- **Fix (optional):** Run `npm install-scripts ls` to review them, then `npm install-scripts approve <pkg>` if you want them to run.

### Deprecation warning: `uuid@8.3.2`
- **Impact:** Harmless. It's used by Docusaurus itself, so there's nothing to change in this repo.

## Editing the settings file (`docusaurus.config.js`)

### An edit didn't take effect
- **Symptom:** The change was visible in the editor but not in the file on disk.
- **Cause:** The file wasn't saved, or the wrong copy was open (see "The files were copied, not moved").
- **Fix:** Press **Ctrl+S**. An unsaved file shows a dot or `*` next to its name in Notepad, and a white dot ● on the tab in VS Code.

### A block appeared twice after deleting lines
- **Symptom:** The `feedOptions` block was duplicated.
- **Cause:** An accidental **Ctrl+V** pasted the clipboard's last contents.
- **Fix:** Delete the extra copy. JavaScript doesn't report duplicates (it silently uses the last one), so they're easy to miss.

### Small punctuation mistakes
- **Tagline with a space:** `tagline: ' '` (with a space between the quotes) is harmless but not truly empty. Use `''`.
- **Watch out:** keep the quotes and the trailing comma on every setting. The `copyright` line uses backticks (`` ` ``), not single quotes, because it inserts the current year.
- **Extra spaces at the start of a line** don't matter in JavaScript. In YAML files like `blog/authors.yml` they do: use spaces, never Tab.

### Template links pointing to Facebook
- **Symptom:** The template's blog "Edit this page" link (`editUrl`), the navbar's GitHub link and the footer links all point to the Docusaurus project on Facebook's GitHub.
- **Fix:** Delete `editUrl`, replace the navbar items, and remove the footer `links` block.

## Previewing the site locally

### `localhost:3000` shows "Page Not Found"
- **Symptom:** After `npm start`, the bare `http://localhost:3000/` shows a 404 page.
- **Cause:** `baseUrl` is `/portfolio/` (needed for GitHub Pages), so the site is served under that path.
- **Fix:** Open `http://localhost:3000/portfolio/`. The terminal prints this address after "Docusaurus website is running at".

### Changed the color to blue, but the site still looked teal and dark
- **Symptom:** After changing `--ifm-color-primary` in `src/css/custom.css` to office blue, the homepage still had a dark background and a teal banner.
- **Cause:** My computer is in dark mode, so the site used the **dark mode** colors in the `[data-theme='dark']` block, which were still the template's teal. The new blue only applied in light mode.
- **Fix:** In `docusaurus.config.js`, set `colorMode` to `defaultMode: 'light'`, `disableSwitch: true` and `respectPrefersColorScheme: false`, so the site is always white with blue accents. Restart `npm start` if the change doesn't show.

### GitHub.com still shows an empty repo
- **Cause:** New and changed files stay on your computer until you **commit and push** in GitHub Desktop.
- **Fix:** Nothing is wrong. To see local changes, open GitHub Desktop, check that **Current repository** is `portfolio`, and look at the **Changes** tab.

## Building the site (`npm run build`)

### Build fails: "Docusaurus found broken links!"
- **Symptom:** `npm run build` stops with `[ERROR] Error: Unable to build website for locale en`, then lists `/portfolio/about`, `/portfolio/resume`, `/portfolio/projects` and `/portfolio/how-i-built-this` as broken on every page.
- **Cause:** The navbar links to four pages that don't exist yet. The navbar is on every page, so every page reports the same links. `npm start` only shows "Page Not Found" for them, but `npm run build` refuses to finish, because `onBrokenLinks: 'throw'` blocks broken links from reaching the live site.
- **Fix:** Create the four pages in `src/pages` (`about.md`, `resume.md`, `projects.md` and `how-i-built-this.md`), even as placeholders. **Don't** change `onBrokenLinks` to make the error go away, because then real broken links would slip through later.

### Build fails: "`description` must be a string"
- **Symptom:** `npm run build` stops with `The following front matter: description: null contains invalid values for field(s): description`, then `Processing of page source file path=projects.md failed`.
- **Cause:** The page's front matter (the settings between the two `---` lines) had `description:` with nothing after it. YAML reads an empty value as "null" (nothing), and Docusaurus requires the description to be text.
- **Fix:** Either delete the `description:` line, or give it a value, for example `description: Selected work by Diana John`. The page body was also empty, which is allowed but shows a blank page, so add a line like `Coming soon.`
- **Lesson:** Run `npm run build` after every change, even small ones, before committing.

### Build fails: "MDX compilation failed … Unexpected character `!`"
- **Symptom:** `npm run build` stops with `MDX compilation failed for file "…\blog\2026-11-18-where-our-brackets-went.md"` and `Unexpected character '!' (U+0021) before name`, pointing at line 11.
- **Cause:** Line 11 was `<!-- truncate -->`, an HTML comment. Docusaurus reads blog posts as MDX, which doesn't accept HTML comments. The `!` in `<!--` is the "unexpected character".
- **Fix:** Use the MDX comment form, `{/* truncate */}`. Docusaurus still recognizes it as the marker for where the post preview ends. (The error message itself suggests this: "to create a comment in MDX, use `{/* text */}`".)
- **Note:** The broken line came from a draft Claude wrote. The build caught it before it reached GitHub.

### Build fails on my computer: "Failed to load native binding" (SWC)
- **Symptom:** In December 2026, `npm run build` failed on my Windows computer with `Error: Failed to load native binding` from `@swc/html`, ending in `SWC native addon: load verified addon C:\Users\…\AppData\Local\swc\…node: LoadLibraryExW failed`. It had worked in November, and none of my content changes caused it.
- **Cause:** Docusaurus uses SWC, a fast helper with a Windows-specific program file, to compress the finished pages. Windows refuses to load that file. The first message, `Cannot find module './swc-html.win32-x64-msvc.node'`, is normal; the `LoadLibraryExW failed` line is the real failure.
- **Tried, didn't fix it:** Deleting `node_modules` and running `npm ci`. Deleting SWC's cache folder (`rmdir /s /q "%LOCALAPPDATA%\swc"` in Command Prompt).
- **Impact:** Only my computer. GitHub builds the site on its own Linux machines when I deploy, and `npm start` (the local preview) doesn't use this helper.
- **Still open:** Likely a missing Microsoft Visual C++ Redistributable, or Windows security blocking the file.
- **Command Prompt vs PowerShell:** `Remove-Item` is a PowerShell command. In Command Prompt, delete a folder with `rmdir /s /q <folder>`.

### Build warning: `localStorage is not available because --localstorage-file was not provided`
- **Impact:** Harmless. It comes from an experimental feature in Node 26, and the build still completes.

## Docs checks on pull requests (Vale, codespell, Lychee)

### Vale passed, but it checked nothing
- **Symptom:** All three checks were green on the first pull request, but Vale never flagged anything, not even text that broke my own rules.
- **Cause:** `.vale.ini` was empty (0 bytes). With no styles, rules or word list, Vale had nothing to report, so it passed. My custom rule (`Telecom5G.yml`) was in the repo but never ran.
- **Fix:** Fill in `.vale.ini`: `StylesPath`, `MinAlertLevel`, `Packages = Google`, `Vocab = Portfolio`, and a `[*.{md,mdx}]` section with `BasedOnStyles = Vale, Google, Portfolio`.
- **Lesson:** A passing check means the tool found nothing. It doesn't mean the tool looked.

### Vale was still green after the fix
- **Cause:** The Vale GitHub action only checks lines that a pull request adds or changes. The fix changed `.vale.ini`, not any Markdown page, so Vale had nothing new to read.
- **Fix:** Test the test. Add a line with a deliberate mistake (for example `5g` and `3gpp`) to a Markdown file in the pull request and push. Vale should fail with messages from your own rule, such as `[Portfolio.Telecom5G] Use '5G' instead of '5g'.` Then remove the test line.

### Vale flagged a line I hadn't touched in the test
- **Symptom:** The 5G test also failed on the README placeholder `Placeholder — README coming soon.`
- **Cause:** `[Google.EmDash] Don't put a space before or after a dash.` A real mistake that the test happened to expose.
- **Fix:** Rewrite the line without spaced dashes.

### Vale's own spell checker duplicated codespell
- **Cause:** `BasedOnStyles = Vale` turns on `Vale.Spelling`, which flags technical words (AsciiDoc, Gerrit, DITA) as errors. codespell already checks spelling.
- **Fix:** Add `Vale.Spelling = NO` under `[*.{md,mdx}]` in `.vale.ini`.

### Every Vale warning failed the pull request, not only errors
- **Symptom:** After fixing the only error in my first blog post, Vale still failed. The remaining findings were warnings and suggestions, such as `[Google.We] Try to avoid using first-person plural like 'we'`.
- **Cause:** The workflow sets `fail_on_error: true`. In the Vale action, that fails the check on any reported finding, including warnings and suggestions. (Claude first told me warnings wouldn't fail the check. That was wrong, and the second run proved it.)
- **Fix:** Blog posts are meant to be first person, so I run Vale on the blog with errors only. In `docs-checks.yml`, the `vale` job checks `src/pages` and `README.md` with the original settings, and a new `vale-blog` job checks `blog` with `vale_flags: "--minAlertLevel=error"`. Confirmed on PR #2: `vale`, `vale-blog`, codespell and links all passed.
- **Why not change `.vale.ini`:** `MinAlertLevel` is a global setting. Vale doesn't allow a different value for one folder, so the per-folder difference has to live in the workflow.
- **Watch out:** With the original settings, editing the About or Resume page can fail Vale on normal first-person words like "I" and "my".

### "How I built this" is first person too
- **Cause:** The strict `vale` job checked all of `src/pages`, and the How I built this page is written in first person ("I", "my"), so it would fail on warnings.
- **Fix:** The strict `vale` job now lists its pages by name, and the errors-only `vale-blog` job checks `blog` plus `src/pages/how-i-built-this.md`. The page still gets checked for real errors, such as my telecom terms.
- **Update (December 2026):** Editing the About and Resume pages, and rewriting the README, hit the same problem: first-person words and passive phrases ("is merged") are warnings or suggestions, and the strict job fails on those. All three moved to the errors-only list. The strict `vale` job now checks only `src/pages/projects.md`.
- **Watch out:** Because pages are listed by name, a **new** page in `src/pages` isn't checked by Vale until I add it to one of the two `files:` lists in `docs-checks.yml`.

### A workflow file stops working because of indentation
- **Symptom:** In `docs-checks.yml`, `files:` was indented 8 spaces, while `fail_on_error:` below it was indented 10.
- **Cause:** In YAML, indentation shows what belongs to what. `files:` has to sit inside `with:`, lined up with the other settings. With the wrong indentation, GitHub can't read the workflow, and none of the checks run.
- **Fix:** Line up every setting under `with:` in the same column. Use spaces, never Tab.
- **Happened twice:** Pasting a whole new `files:` line over the old one also replaced its leading spaces. To avoid it, select only the value after `files: ` (from `'[` to `]'`) and paste over that, so the indentation stays as it was.

### Error: "reviewdog: Too many results (annotations) in diff"
- **Cause:** GitHub shows at most 10 warning and 10 error annotations per step, so long result lists get cut off.
- **Impact:** This message on its own doesn't mean there are hidden errors. Errors and warnings have separate limits, so if no error annotations appear, there were no errors.
- **Fix:** To see every finding, open the run in the **Actions** tab and read the full log of the Vale step.

### Vale flagged a date range on my resume
- **Symptom:** `[Google.EmDash] Don't put a space before or after a dash.` on `src/pages/resume.md` line 21, `Nov 2022 – Dec 2026`.
- **Cause:** Google style writes ranges with a dash and no spaces around it. The rule covers the shorter en dash (–) in date ranges too, not only the long em dash (—). The other dates on the page have the same spaces, but Vale only checks lines a pull request changes, and line 21 was the only date I edited.
- **Fix:** Remove the spaces: `Nov 2022–Dec 2026`. For consistency, use the same format for every date range on the page.

### Commas and periods go inside quotation marks
- **Symptom:** `[Google.Quotes] Commas and periods go inside quotation marks.` on `with "The following example…", so`.
- **Fix:** Rewrite the sentence, or, when quoting literal text, use code formatting: `` `The following example…` ``. Vale skips code.

### Lychee: "Cannot resolve root-relative link"
- **Symptom:** The links check failed with `[ERROR] … Cannot resolve root-relative link '/blog/2026/11/18/where-our-brackets-went': To resolve root-relative links in local files, provide a root dir`.
- **Cause:** A link that starts with `/` means "from the root of the website". Docusaurus understands it (so `npm run build` passed), but Lychee checks the Markdown files, not the built site, so it can't tell where `/blog/…` points.
- **Fix:** Use the full address, `https://dianacjohn.github.io/portfolio/blog/2026/11/18/where-our-brackets-went`. Lychee checks it online and will catch it if the post ever moves.
- **Trade-off:** In a local preview (`npm start`), the link opens the live site instead of the local copy.
- **Also good to know:** A blog post's address includes its date (`/blog/2026/11/18/…`), taken from the file name, not just `/blog/<name>`.

### The link checker skips LinkedIn
- **Cause:** LinkedIn blocks automated tools and answers link checkers with an error (often status 999), even when the page works in a browser. Without an exception, Lychee would fail every pull request on the LinkedIn link on the Resume page.
- **Fix:** `.lycheeignore` contains `https://www.linkedin.com/.*`, so Lychee skips LinkedIn links. Check them by hand now and then.

### GitHub Desktop showed "Failed" while the checks were still running
- **Cause:** While a new run is in progress, GitHub Desktop keeps showing the previous run's result next to steps with yellow "in progress" dots.
- **Fix:** Wait for the run to finish, then reopen the checks popup or click **Re-run Checks** to refresh.

### Warning: "Node.js 20 is deprecated … actions/checkout@v4"
- **Impact:** Harmless for now. GitHub runs the action on Node 24 anyway.
- **Fix (later):** Change `actions/checkout@v4` to `actions/checkout@v5` in the workflow files.
- **Also seen:** "The ubuntu-latest label will migrate to Ubuntu 26". Only an announcement, so nothing to do.

## Publishing to GitHub Pages

### Ran the deploy workflow twice
- **Symptom:** The Actions tab lists a second "Deploy to GitHub Pages" run that you didn't mean to start.
- **Impact:** Harmless. Each run builds from the latest files on `main` and republishes the same site. If two overlap, `concurrency: cancel-in-progress` in `deploy.yml` cancels the older one, which then shows a grey "cancelled" icon (not an error).
- **Tip:** After clicking **Run workflow**, wait a few seconds for the new run to appear in the list rather than clicking again.

## Adding pages and links

### The "Portfolio" navbar link opens the homepage
- **Symptom:** Clicking **Portfolio** goes to the homepage, even though the build succeeds.
- **Cause:** A page at `/portfolio` has the same name as the site's `baseUrl` (`/portfolio/`). Docusaurus treats a link that already starts with the base path as complete, so `to: '/portfolio'` opens `/portfolio/`, the homepage.
- **Fix:** Name the page `projects.md` and link it with `to: '/projects'`. The label can still say "Portfolio". (Used from the start in the rebuild.)
- **Lesson:** A successful build doesn't mean every link goes to the right page. Click through the pages in a browser.

### A link's `#section` name doesn't match its heading
- **Symptom:** Some Nokia doc anchors are named differently from the section they open. `#enabling_usb_boot` opens "Disabling the USB interface", and `#application_hot_restart_ahr` opens "Non-Stop Routing".
- **Cause:** Section IDs stay the same when headings are renamed.
- **Fix:** Label each link with the heading readers will see, and check each link in a browser.

### Links point to a specific release (`26-10`)
- **Risk:** If Nokia removes old releases from its site, these links will break. Docusaurus doesn't check links to other websites.
- **Fix:** Re-check the Portfolio links every few months, and update `26-10` to the current release when needed.

## Converting the resume (.docx) to Markdown

### `pandoc` is not installed
- **Fix:** A `.docx` is a zip of XML files, so its text can be read from `word/document.xml` without installing anything. To install pandoc for future conversions, run `winget install JohnMacFarlane.Pandoc`.
- **Note:** The older `.doc` format isn't XML. Re-save it as `.docx` in Word first.

### Lines ran together or split apart
- **Symptom:** "Networking" and "Observability & Cloud-Native" came out as one paragraph.
- **Cause:** The Word file used manual line breaks within one paragraph.
- **Fix:** Separate them by hand, and read the converted page side by side with the original.

### Two lines show up as one
- **Cause:** Markdown ignores a single line break inside a paragraph.
- **Fix:** End the first line with a backslash (`\`), or leave a blank line between them.

### The right-side table of contents is cramped
- **Fix:** Add `toc_max_heading_level: 2` to the page's front matter so only the main sections appear.

### Linking to a downloadable PDF
- **Tip:** Put the PDF in `static/` and link to it with `[Download resume (PDF)](pathname:///Diana_John_Content_Engineer_Resume.pdf)`. The `pathname://` prefix marks it as a plain file and not a page, and Docusaurus still adds `/portfolio/` to the address.
- **Privacy:** A PDF can include details, like a phone number, that you left off the web page. Check it before publishing.
