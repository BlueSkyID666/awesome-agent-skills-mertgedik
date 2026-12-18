# Adoption metrics

The catalog does not compute a subjective "quality" score. It offers separate, attributed observations:

| Field | Scope | Meaning |
| --- | --- | --- |
| Stars | GitHub source repository | Accounts that starred the upstream repository |
| Forks | GitHub source repository | Number of forks of the upstream repository |
| Installs | Individual skills.sh listing | Installs reported by that provider for the named skill |
| Pushed at | GitHub source repository | Last push time returned by the provider; not proof of individual skill maintenance |
| Star change | GitHub source repository | Difference between separate dated exact observations, not a growth rate |

Initial observations were read from public GitHub and skills.sh pages on 2026-12-18. Display-rounded values are stored as both the original displayed label and its approximate numeric equivalent (e.g. 1.3M becomes 1,300,000). They are not falsely represented as precise counts. Dates are observation dates, not necessarily the timestamps at which providers last computed each number.

All observations are in `metrics.json`, separate from the catalog. Numbers are neither endorsements nor safety certifications. Install figures are provider-specific, not unique people or universal download totals. Repository stars do not measure the popularity of every individual skill inside that repository. Do not infer missing figures or sum the same source repository repeatedly. Ties in rounded numbers have no meaningful order.

## Refresh

`python scripts/catalog.py refresh-github` retrieves repository counts from the official GitHub REST API. It uses an optional `GITHUB_TOKEN` environment variable, retains previously known observations on API failures, and regenerates the README. It never fetches or runs upstream skill code. A GitHub Actions workflow can perform weekly refreshes using a repository-scoped token on the default branch. Run twice on different dates to establish a measured change; no historical values are fabricated.

Individual skill snapshots can be refreshed independently from [skills.sh](https://skills.sh/) with their source link and observation date, or by contributing an authorized API-derived observation using the provider's [documented API](https://skills.sh/docs/api). The catalog does not require a Vercel project or a paid API. Until refreshed, old observations remain explicitly dated. For live global trends, consult the provider directly.

Search options include `--sort installs`, `--sort stars`, `--sort updated` and `--sort trending` (source-repository star change where available). Missing metrics sort after known values.
