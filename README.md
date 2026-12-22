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
  <img alt="Interface language" src="https://img.shields.io/badge/Interface-Persian%20%7C%20RTL-8b5cf6?style=flat-square">
</p>

---

## Overview

**Kaizen OS** is a lightweight weekly planner built to turn a list of recurring tasks into a practical schedule. It combines priority-aware task planning, a 24-hour day timeline, daily execution check-ins, and a compact performance report in a single HTML file.

The planner is intentionally browser-first: there is no application server, database account, package manager, or build pipeline to configure. Your working data is stored in the browser on your device.

> **Current build:** The application UI is Persian (Farsi) and right-to-left. This README is in English for the repository. The language selector is scaffolded in the source, but this release currently ships only the Persian locale.

## Highlights

<table>
  <tr>
    <td width="50%">
      <h3>Weekly task library</h3>
      Define task names, categories, priorities, duration per occurrence, weekly frequency, and optional subtasks.
    </td>
    <td width="50%">
      <h3>Conflict-aware scheduling</h3>
      Automatically place recurring tasks into available slots across Saturday–Friday while preventing time overlaps.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>Priority-based execution</h3>
      Separate tasks into mandatory, essential, important, and optional levels. Focus mode can show only mandatory and essential work.
    </td>
    <td width="50%">
      <h3>Daily focus</h3>
      See the current or next scheduled block, mark work complete or skipped, and choose one primary task with two backup tasks.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>Recovery when behind</h3>
      Use the guided “I’m behind” flow to keep essential work visible, move selected important tasks into Friday when capacity permits, and skip optional tasks when needed.
    </td>
    <td width="50%">
      <h3>Progress analytics</h3>
      Review weighted daily scores, weekly execution, planned-versus-completed blocks, category time distribution, a four-week activity map, and consistency streaks.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>Focus timer</h3>
      Built-in 50/10 focus-and-break timer for supported work blocks.
    </td>
    <td width="50%">
      <h3>Weekly PDF report</h3>
      Generate a print-friendly report with daily schedules and a weekly overview. Use the browser’s print dialog and choose “Save as PDF.”
    </td>
  </tr>
</table>

Additional details include editable colour-coded categories, manual time-block editing, 15-minute shifts, empty-slot filling, quick tasks, undo for recent changes, and responsive navigation for small screens.

## How scheduling works

1. Add task templates in **Tasks**: a title, category, priority, duration, and how many times the task should occur each week.
2. Set the preferred waking and sleep boundaries in **Settings**.
3. Open **Layout** and run automatic scheduling. The scheduler places tasks into available space, prioritizes higher-priority work, and rejects overlapping blocks.
4. Review the proposed schedule, adjust individual blocks if needed, and keep the week aligned with your real constraints.
5. Use **Home** to track execution. Visit **Reports** to inspect consistency and export a printable weekly report.

Each day is modelled on a 24-hour timeline, but automatic placement respects the configured planning window. Unscheduled time remains available instead of being silently treated as completed work.

## Scoring model

The daily score is a weighted execution indicator, not a judgement of task quality:

| Priority | Weight |
|---|---:|
| Mandatory | 3 |
| Essential | 3 |
| Important | 2 |
| Optional | 1 |

Completed scheduled tasks contribute their priority weight. The result is converted to a score from **0 to 5**. A score of **4/5 or higher** counts as a successful day in the current implementation. The reports also show completion states and trends to give the score more context.

## Run locally

### Requirements

- A modern browser (Chrome, Edge, Firefox, or Safari).
- No Node.js, npm, Python package, or backend service is required for the application itself.
- Internet is only needed to load the optional Vazirmatn web font; fallback fonts are defined.

### Option A — Open the HTML file

Download `Kaizen-OS.html` and open it in a modern browser. Browser storage behaviour for `file://` URLs can vary, so a local HTTP origin is recommended for consistent persistence.

### Option B — Serve it locally (recommended)

Clone the repository and start a simple static server from the project directory:

```bash
git clone https://github.com/Yami-no-Mi/kaizen-os.git
cd kaizen-os
python -m http.server 8000
```

Open <http://127.0.0.1:8000/Kaizen-OS.html>.

Stop the server with `Ctrl+C`. The server only serves the static file; it does not receive or store your task data.

## Data, privacy, and recovery

- The current build autosaves to browser-local `localStorage` and `IndexedDB`.
- Data is tied to the same browser profile and origin. Use the same browser and URL between sessions.
- The current build has **no account system, configured cloud sync, or dedicated JSON export/import workflow**.
- Clearing browser/site data, using a private window, switching browsers, or changing the local URL can make existing data unavailable. Do not clear browser storage unless you are prepared to lose the planner state.
- The app may request the Vazirmatn font from Google Fonts when online; the planner does not submit task data to a backend in this build.

For a public repository, do not commit personal task history or screenshots containing private information.

## Project structure

```text
kaizen-os/
├── Kaizen-OS.html               # Self-contained UI, styles, state, scheduling, and reports
├── README.md                    # Project documentation
└── docs/
    └── assets/
        └── kaizen-banner.svg    # README banner artwork
```

## Current limitations

- The shipped interface is Persian/Farsi and RTL; an English UI translation is not included in this release.
- Data is browser-local. There is no configured cross-device sync or server-side account.
- This is a single-file browser app rather than a packaged desktop or hosted SaaS application.
- The current version has no dedicated data export/import controls. Treat browser storage as persistent working data, not as a portable backup.

## Roadmap ideas

- Complete English localisation while retaining the Persian RTL interface.
- Add validated export/import for a portable backup file.
- Add automated browser-level interaction tests and accessibility checks.
- Improve schedule validation and make the scheduler’s decisions easier to inspect.

## Author

Created by [Yami-no-Mi](https://github.com/Yami-no-Mi).

## License

No `LICENSE` file is included in this release yet. Public visibility alone does not grant permission to reuse, modify, or redistribute the source. Add an explicit license if you intend to grant those rights.
