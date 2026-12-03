<div align="center">
  <img src="docs/assets/kaizen-mark.svg" width="88" alt="Kaizen OS mark" />
  <h1>Kaizen OS</h1>
  <p><strong>A personal execution system built around consistency, evidence, and measurable progress.</strong></p>
  <p>One fixed week. One source of truth. Small improvements backed by data.</p>

  <p>
    <a href="https://github.com/Yami-no-Mi/kaizen-os/actions/workflows/quality.yml"><img alt="Quality checks" src="https://github.com/Yami-no-Mi/kaizen-os/actions/workflows/quality.yml/badge.svg"></a>
    <a href="https://github.com/Yami-no-Mi/kaizen-os"><img alt="GitHub repository" src="https://img.shields.io/badge/GitHub-Yami--no--Mi%2Fkaizen--os-181717?logo=github&logoColor=white"></a>
    <a href="https://www.python.org/downloads/"><img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white"></a>
    <img alt="No third-party dependencies" src="https://img.shields.io/badge/dependencies-zero-28A745">
    <img alt="Vanilla HTML, CSS and JavaScript" src="https://img.shields.io/badge/frontend-HTML%20%2F%20CSS%20%2F%20JS-8B5CF6">
    <img alt="Local-first" src="https://img.shields.io/badge/storage-local--first-0EA5E9">
    <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-64748B.svg"></a>
  </p>

  <p>Created and maintained by <a href="https://github.com/Yami-no-Mi"><strong>@Yami-no-Mi</strong></a> · <a href="https://github.com/Yami-no-Mi/kaizen-os">Repository</a></p>

  <p>
    <a href="#quick-start">Quick start</a> ·
    <a href="#features">Features</a> ·
    <a href="#system-design">System design</a> ·
    <a href="#data-model">Data model</a> ·
    <a href="#development">Development</a> ·
    <a href="docs/GITHUB_PUBLISHING.md">Publish to GitHub</a>
  </p>
</div>

---

## Preview

<p align="center">
  <img src="docs/assets/kaizen-dashboard-desktop.png" alt="Kaizen OS desktop dashboard with execution metrics, weekly progress charts, goal indicators, and the fixed time budget" width="100%">
</p>

<p align="center"><sub>Desktop · Analytics-first dashboard, fixed weekly plan, execution charts, goal progress, and protected recovery time.</sub></p>

<p align="center">
  <img src="docs/assets/kaizen-dashboard-mobile.png" alt="Kaizen OS responsive mobile dashboard with metric cards and bottom navigation" width="340">
</p>

<p align="center"><sub>Mobile · Responsive layout with compact KPI cards and persistent bottom navigation.</sub></p>

> The screenshots use illustrative demo activity to show non-empty charts and KPI states. A fresh local installation starts with empty activity logs. The demo activity is not written to the live JSON file.

## Why Kaizen OS?

Kaizen OS is a local-first personal execution dashboard designed to make a fixed weekly plan easier to follow and easier to evaluate. It is intentionally not a task-generation tool, a calendar replacement, or a productivity game that rewards busyness.

The central loop is:

**Plan → Execute → Record evidence → Measure → Review → Make one small adjustment.**

The schedule is defined in advance. Daily interaction focuses on recording task status, notes, actual time, habits, sleep, and review outcomes. This makes the system useful for studying execution patterns without constantly rebuilding the plan.

## Features

<table>
  <tr>
    <td width="50%">
      <h3>Analytics dashboard</h3>
      Weekly KPI cards, native SVG charts, category allocation, goal progress, a day-by-day completion view, and an XP/level summary.
    </td>
    <td width="50%">
      <h3>Fixed weekly plan</h3>
      Seven predefined days, 24 hours per day, 168 hours per week, and a clear separation between tracked work and support time.
    </td>
  </tr>
  <tr>
    <td>
      <h3>Daily execution log</h3>
      Mark blocks as Pending, Done, Partial, or Skipped; add short notes and optionally record actual minutes.
    </td>
    <td>
      <h3>Habits and recovery</h3>
      Track morning planning, walking, daily shutdown, and actual sleep without mixing habits into work-block completion.
    </td>
  </tr>
  <tr>
    <td>
      <h3>Weekly KPI snapshots</h3>
      Save or update a single snapshot per week, view historical performance, and export a portable KPI report.
    </td>
    <td>
      <h3>Local-first persistence</h3>
      A small Python standard-library server writes all ongoing state to one adjacent JSON file using atomic replacement.
    </td>
  </tr>
  <tr>
    <td>
      <h3>Weekly Kaizen review</h3>
      Capture wins, blockers, evidence, and exactly one proposed adjustment for the following week.
    </td>
    <td>
      <h3>Portable and dependency-light</h3>
      No database service, Node build chain, frontend framework, or third-party Python package is required.
    </td>
  </tr>
</table>

## System principles

These are product rules, not optional dashboard preferences:

1. **The weekly plan stays fixed.** The dashboard does not offer a task editor or a task-creation workflow.
2. **Every day accounts for 24 hours.** The full week accounts for 168 hours.
3. **Tracked work and support time are different.** Sleep, meals, transitions, buffer, and free time remain in the time budget but do not require a completion status.
4. **Completion reflects recorded execution.** Planned time alone is not progress; status, evidence, actual time, and review notes provide context.
5. **Sleep and recovery are protected.** Unfinished work is not automatically paid back by cutting sleep or buffer time.
6. **Weekly changes stay small.** The review should identify at most one adjustment for the next week.
7. **Data is portable.** The primary file is JSON and can be backed up or moved without a separate database.
8. **XP is motivational, not moral.** It is derived from recorded behavior and is not a measure of personal worth or output quality.

## Schedule and KPI rules

### Weekly budget

| Budget | Hours | Meaning |
|---|---:|---|
| Total weekly time | 168 | 24 hours × 7 days |
| Tracked blocks | 71 | Work, study, training, roadmap, and other explicitly tracked blocks |
| Support blocks | 97 | Sleep, meals, transitions, buffer, and personal time |

The underlying weekly plan is preserved from the original personal system. The English localization changes labels and explanations, not task identifiers, scheduled durations, or scoring rules.

### Completion weighting

For each tracked block, planned hours are weighted by status:

| Status | Weight |
|---|---:|
| `Done` | 100% |
| `Partial` | 50% |
| `Pending` | 0% |
| `Skipped` | 0% |

The tracked-hour completion rate is calculated as:

```text
Completion rate = equivalent completed tracked hours / planned tracked hours × 100
```

The current-week dashboard excludes future days from to-date progress. Daily progress is calculated from that day's tracked blocks only.

### Weekly targets

| Metric | Target |
|---|---:|
| Software Architect roadmap | 8 hours |
| WHOOP & U-FITPRO oversight | 14 hours |
| Core company engineering work | 21 scheduled hours |
| University | 15 scheduled hours |
| Gym | 6 fully completed sessions |
| English practice | 4 sessions of 30 minutes |
| Sleep habit | At least 7.5 hours logged per night |

Three daily check-in habits are tracked independently: morning planning, morning walk, and daily shutdown. Missing sleep data does not count as a successful sleep habit.

### XP and levels

The current model awards **5 XP per equivalent completed tracked hour** and **2 XP per successful habit**. Levels are thresholds layered on top of recorded data; they do not alter the underlying schedule or KPI calculations. Weekly history is capped at 104 snapshots.

## Quick start

### Requirements

- Python **3.10 or newer**
- A modern browser (Chrome, Edge, Firefox, or Safari)
- Internet access is optional; it is only needed to load the remote Google Fonts stylesheet. A system font fallback is provided.

### Windows

1. Download or clone this repository.
2. Keep the application files together in the same directory.
3. Double-click `run_kaizen_windows.bat`.
4. The launcher starts the local server and opens the dashboard.
5. Keep the terminal window open while using the app.

### Linux / Ubuntu

```bash
chmod +x run_kaizen_linux.sh
./run_kaizen_linux.sh
```

### Run manually

```bash
python kaizen_server.py
```

Then open [http://127.0.0.1:8765/](http://127.0.0.1:8765/) in your browser.

To use a different local port:

```bash
python kaizen_server.py 8766
```

> **Important:** Do not open the HTML file directly with a `file://` URL if you want automatic writes to `kaizen_os_data.json`. Use one of the launchers or run the server manually. The server binds to loopback (`127.0.0.1`) and is intended for local use, not public hosting.

## Project structure

```text
kaizen-os/
├── kaizen_personal_os.html     # UI, styles, embedded immutable plan, client logic
├── kaizen_os_data.json         # Created locally on first run; ignored by Git
├── kaizen_os_data.example.json # English schema/plan reference with empty logs
├── kaizen_server.py            # Local HTTP server and JSON persistence API
├── run_kaizen_windows.bat      # Windows launcher
├── run_kaizen_linux.sh         # Linux / Ubuntu launcher
├── tests/
│   └── test_project_integrity.py
├── scripts/
│   └── check_project.py
├── docs/
│   ├── GITHUB_PUBLISHING.md
│   └── assets/                 # README logo and UI screenshots
├── .github/
│   └── workflows/quality.yml
├── CITATION.cff                # Citation and release metadata
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
└── README.md
```

## System design

Kaizen OS deliberately uses a small number of moving parts:

```mermaid
flowchart TD
    A[Browser UI<br/>HTML · CSS · JavaScript] -->|GET /api/state| B[Local Python server]
    A -->|POST /api/state| B
    B --> C[Validate schema and fixed plan]
    C --> D[kaizen_os_data.json]
    D -->|Load state| B
    A --> E[Calculate progress, goals, habits and XP]
    E --> F[Render KPI cards and SVG charts]
```

### Frontend

- Single-page HTML/CSS/JavaScript with no build step.
- Native SVG charts are rendered from the current state; no chart runtime is required.
- Responsive desktop, tablet, and mobile layouts.
- English UI with an explicit document language and left-to-right layout.

### Local persistence API

| Method | Route | Purpose |
|---|---|---|
| `GET` | `/api/health` | Check whether the local server is reachable |
| `GET` | `/api/state` | Load the current data file |
| `POST` | `/api/state` | Validate and persist the full application state |

The server uses Python's standard library only. Save operations write to a temporary file and replace the main JSON file atomically, reducing the chance of a partially written state if the process is interrupted.

### Data model

The repository includes `kaizen_os_data.example.json` as a reference fixture. On first launch, the server creates the live `kaizen_os_data.json` beside the application if it is missing. The live file is ignored by Git so your activity log, sleep history, personal notes, and KPI snapshots are not accidentally committed.

The persistent file contains:

- The fixed plan and its versioned schema
- Daily task logs, status, notes, and actual minutes
- Habit check-ins and sleep duration
- Daily review fields and the weekly review
- One KPI snapshot per week and a rolling history of up to 104 weeks
- Creation and last-update timestamps

The app validates `schemaVersion` and the plan's seven-day / 24-hour invariants. It does **not** silently overwrite an existing malformed data file; recover from a backup or repair the JSON first.

## Development

Run the project integrity checks with the Python standard library:

```bash
python -m unittest discover -s tests -v
python scripts/check_project.py
```

The checks cover the embedded plan, JSON schema, time-budget invariants, localization, and JavaScript syntax when Node.js is available.

### Data safety

- `kaizen_os_data.json` is the primary source of truth.
- **Back up this file before restoring another JSON file.** Restore replaces current state.
- The downloadable JSON backup is a copy; it does not replace the live data file.
- KPI report exports are reports, not full backups.
- The local server intentionally accepts loopback requests only.
- The fixed schedule is personal by design. Review the plan embedded in the HTML and the example JSON before publishing this repository publicly; rename or anonymize personal details if you do not want them visible.

## Scope and limitations

- This is a local-first personal dashboard, not a multi-user hosted service.
- The server does not provide authentication because it is designed to bind only to the local loopback interface.
- Browser-local fallback storage can be used if the Python server is unavailable, but it does not write to the adjacent JSON file.
- The app has no cloud sync, account system, or server-side database by design.

## Roadmap

- [x] Fixed 168-hour weekly plan
- [x] Tracked versus support time model
- [x] Habit and sleep tracking
- [x] KPI snapshots and historical review
- [x] Single-file JSON persistence
- [x] English UI and GitHub-oriented documentation
- [x] Integrity tests and CI workflow
- [ ] Add a guided first-run demo state that is separate from the user's live data
- [ ] Add more explicit keyboard-navigation and screen-reader testing
- [ ] Add an optional data migration utility for future schema versions

## Contributing

Bug reports and focused improvements are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. For repository setup and a public-release checklist, see [Publishing to GitHub](docs/GITHUB_PUBLISHING.md). Changes should preserve the fixed-plan invariant, avoid adding dependencies without a clear reason, and include tests for changes to calculations or persistence.

## License

Released under the MIT License. See [LICENSE](LICENSE).

---

<div align="center">
  <sub>Built by <a href="https://github.com/Yami-no-Mi">Yami-no-Mi</a> around a simple idea: consistency is a system, not a mood.</sub>
</div>
