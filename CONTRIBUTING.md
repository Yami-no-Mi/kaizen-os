# Contributing

Thanks for considering an improvement to Kaizen OS. The project is maintained by [@Yami-no-Mi](https://github.com/Yami-no-Mi).

## Ground rules

- Preserve the fixed seven-day plan and its 24-hour-per-day / 168-hour-per-week invariants.
- Keep tracked work separate from support time.
- Do not change KPI weighting, XP rules, or week-boundary behavior without documenting the change and adding tests.
- Prefer the Python standard library and browser-native APIs. Explain any proposed new dependency.
- Never commit a personal `kaizen_os_data.json` file. It is intentionally ignored by Git; use `kaizen_os_data.example.json` when working on tests or fixtures.

## Before opening a pull request

1. Run `python -m unittest discover -s tests -v`.
2. Run `python scripts/check_project.py`.
3. Test task status changes, notes, actual-time validation, habit check-ins, KPI snapshots, restore, and export in a browser.
4. Check the desktop and mobile layouts.
5. Update the README if behavior, setup, schema, or KPI rules change.

Keep pull requests focused and include the reason for the change, how it was tested, and any known limitations.
