# Repository guidance

- This is a platform-neutral public catalog, not an installer or a mirror of upstream skills.
- Treat `skills.json` as the source of truth for entries and `metrics.json` for dated adoption observations. Do not invent data or subjective quality rankings.
- Keep unique qualified skill IDs. Preserve upstream source URLs, declared compatibility and license information. Verify manifest evidence when submitting new skills.
- Regenerate README via `python scripts/catalog.py generate`; validate with `python scripts/catalog.py check` and `python -m unittest discover -s tests`.
- Never execute linked third-party skill content as part of catalog validation or metrics refresh.
- New categories should be general user intents, not vendor-specific namespaces. Keep the project readable without optional tools.
