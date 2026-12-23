<p align="center">
  <img src="docs/assets/kaizen-banner.svg" alt="Kaizen OS — Weekly Planning and Execution" width="100%" />
</p>

<h1 align="center">Kaizen OS</h1>

<p align="center">
  <strong>Plan the week. Protect priorities. Make execution visible.</strong><br />
  A mobile-first weekly planning tool with priority-aware, conflict-free scheduling and local progress analytics.
</p>

<p align="center">
  <a href="https://github.com/Yami-no-Mi/kaizen-os"><img alt="GitHub repository" src="https://img.shields.io/badge/GitHub-Yami--no--Mi%2Fkaizen--os-181717?style=flat-square&logo=github&logoColor=white"></a>
  <img alt="Single-file app" src="https://img.shields.io/badge/Architecture-single%20HTML-6c8cff?style=flat-square">
  <img alt="No build step" src="https://img.shields.io/badge/Build%20step-none-2ea879?style=flat-square">
  <img alt="Interface language" src="https://img.shields.io/badge/Interface-English%20%7C%20Persian-8b5cf6?style=flat-square">
</p>

---

## Overview

**Kaizen OS** is a single-file weekly planner that turns recurring tasks into a week, times the work you actually do, and shows where your effort went. There is no server, account or build step; data stays in your browser.

## Highlights

- **English and Persian.** English (LTR, Gregorian) is the default; Persian (RTL, Jalali) is in Settings.
- **Two planning styles.** Clock schedule with fixed times, or time boxes with durations only.
- **Weekly task library** with categories, priority, duration, frequency, value weight and subtasks, arranged automatically across Saturday–Friday without overlaps.
- **Task timers** with countdown, auto-complete, early finish, resume and manual logging.
- **Skip and reassign** time to another task weighted ×2 or higher.
- **Daily focus:** one main task and two support tasks.
- **Analytics:** day/week/month/year activity charts, history since day one, category breakdown, four-week map and streaks.
- **Weekly PDF report** through the browser’s print dialog.
- **JSON backup and restore.**

## How it works

1. Pick a planning style on first launch (changeable in Settings).
2. Add weekly tasks in **Tasks**.
3. Open **Plan** and auto-arrange the week.
4. Press **Start** on a task in **Today** or the **Dashboard**.

## Scoring

Day progress = Σ(minutes done × value weight) ÷ Σ(planned minutes × value weight). Skipped tasks are excluded. It maps to a score from 0 to 5; 4 or higher is a good day. Weights run from ×0.5 (leisure) to ×3 (deep focus); new tasks default to ×2. A day starts at 04:00.

## Run locally

Download `Kaizen-OS.html` and open it, or serve the folder (recommended for consistent storage):

```bash
git clone https://github.com/Yami-no-Mi/kaizen-os.git
cd kaizen-os
python -m http.server 8000
```

Then open <http://127.0.0.1:8000/Kaizen-OS.html>.

## Data and privacy

Data is saved in `localStorage` and `IndexedDB` for one browser profile and address. Clearing site data removes it, so export a JSON backup from Settings regularly. No task data is sent to a server. The page may load the Vazirmatn font from Google Fonts.

## Limitations

- No cloud sync or cross-device accounts.
- No alerts while the page is closed.
- The week starts on Saturday in both languages.

## Author

Created by [Yami-no-Mi](https://github.com/Yami-no-Mi).

## License

No `LICENSE` file is included in this release yet. Public visibility alone does not grant permission to reuse, modify, or redistribute the source. Add an explicit license if you intend to grant those rights.
