# Adoption metrics

The catalog does not compute a subjective quality score.

| Field | Scope | Meaning |
| --- | --- | --- |
| Stars / forks | GitHub source repository | GitHub REST API counts for the upstream repository |
| Installs | Individual skills.sh listing | Provider-reported installations of the named skill |
| Pushed at | GitHub source repository | Last push time, not individual skill maintenance |
| Star change | GitHub source repository | Difference between exact observations on separate dates |

`metrics.json` records the source, observation date and precision for each available value. The December 18, 2026 release replaced display-rounded repository counts with exact GitHub API observations. Individual installation figures were cross-checked on the public skill listing or its repository's skill-specific rows. A displayed value such as 1.3M is represented numerically for sorting, but retains its rounded label and precision. Provider pages may be cached; observation date is not an assertion of the provider's computation timestamp.

A missing observation is omitted in the metrics file and returned as null in search results. Never substitute zero for unavailable data. Installation figures are provider-specific, not unique users or universal downloads. Stars and forks are not skill-level popularity. Counts and publisher type are neither endorsements nor security certifications. Ties in rounded values have no meaningful order.

## Refresh and discovery

`python scripts/catalog.py refresh-github` calls the GitHub REST API once per source, optionally using `GITHUB_TOKEN`. It retains previous observations on failures, reports failures with nonzero exit status and regenerates the README and category pages. It does not fetch or execute third-party skill code. The workflow runs weekly on main with read-only permissions and produces a checked snapshot artifact for a maintainer PR, rather than bypassing review by pushing directly to main.

Automatic skill-specific refresh is deliberately not implemented: the [documented skills.sh API](https://skills.sh/docs/api) requires supported authentication. The project does not depend on Vercel or a proprietary token; maintainers may contribute dated publicly visible counts or authorized API observations. Old observations remain dated.

Use `search --sort installs`, `--sort stars`, `--sort updated`, `--sort verified` or `--sort trending`. Trending means absolute repository star change, not individual skill trends or a growth rate; compare observation intervals. It remains unavailable until two exact observations on different dates exist. For live ecosystem-wide trends, consult [skills.sh](https://skills.sh/).
