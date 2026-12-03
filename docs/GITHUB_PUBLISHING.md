# Publishing Kaizen OS to GitHub

**Project owner:** [Yami-no-Mi](https://github.com/Yami-no-Mi)  
**Target repository:** [Yami-no-Mi/kaizen-os](https://github.com/Yami-no-Mi/kaizen-os)

This repository is prepared for a normal GitHub repository. The app itself remains local-first; GitHub does not provide the Python filesystem API required for persistent writes.

## 1. Review what will become public

Before creating a **public** repository, review the fixed plan embedded in `kaizen_personal_os.html` and the matching fixture in `kaizen_os_data.example.json`. The plan intentionally preserves personal schedule blocks, business names, and university course labels. Keep them unchanged if you want to showcase the real system; anonymize them first if you do not want those details public.

The live `kaizen_os_data.json` file is user state. It is intentionally ignored by Git and must not be added to the repository. The application creates it on first local launch.

## 2. Create an empty GitHub repository

On your GitHub account, [Yami-no-Mi](https://github.com/Yami-no-Mi), create a repository named **`kaizen-os`**. The intended canonical URL is **https://github.com/Yami-no-Mi/kaizen-os**. Do not initialize it with another README, license, or `.gitignore`; this project already contains those files.

## 3. Commit and push

Open a terminal in the extracted project directory:

```bash
git init
git add .
git status --short
git check-ignore -v kaizen_os_data.json
git commit -m "feat: publish Kaizen OS personal execution dashboard"
git branch -M main
git remote add origin https://github.com/Yami-no-Mi/kaizen-os.git
git push -u origin main
```

The remote URL is already configured for your account, `Yami-no-Mi`. If Git reports that `kaizen_os_data.json` does not exist when running `git check-ignore`, that is expected before the first launch; the ignore rule is still present in `.gitignore`.

## 4. Verify the repository after pushing

- `README.md` should render the desktop and mobile screenshots.
- The **Actions** tab should show the `Quality checks` workflow. It runs unit tests and the plan/localization integrity checks on supported Python versions.
- Confirm `kaizen_os_data.json` is not present in the repository file list.
- Clone the repository into a fresh folder and follow the README quick-start instructions to verify first-run data-file creation.

## 5. Recommended portfolio presentation

Use the README as the project landing page. In the GitHub repository description, a concise summary is:

> A local-first personal execution dashboard with a fixed 168-hour weekly plan, evidence-based KPI snapshots, habit tracking, and atomic JSON persistence.

Suggested topics: `productivity`, `dashboard`, `vanilla-javascript`, `python`, `personal-analytics`, `kpi`, `local-first`.
