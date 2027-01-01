# reviewer-stats

> **Fictional story and code.** The practice project of the free
> [MegaLinter training](https://oxsecurity.github.io/megalinter-training/), Level 3.

reviewer-stats computes, every night, how long each pull request waited for its first review.
It was written years before Patchwork and nobody wants to rewrite it. Patchwork reads its numbers.
## How it runs
1. `scripts/nightly.sh` exports the pull requests
2. `stats/compute.py` computes the waiting times
3. `reports/*.sql` fill the dashboards
* Owner: the platform team

## Lint on your machine

MegaLinter git hooks lint your changes without Docker (native mode, beta).
The `pre-commit` hook checks the files of the commit and the `pre-push` hook
checks the whole repository. Both apply fixes and block on errors.

You need [Node.js](https://nodejs.org/), [uv](https://docs.astral.sh/uv/) and,
on Windows, Git Bash. In your clone, run once:

```bash
npx mega-linter-runner@beta --install-linters
npx mega-linter-runner@beta --install-hooks pre-commit pre-push
npx mega-linter-runner@beta --approve-repo
```

The last command shows what the MegaLinter configuration of the repository
would run on your machine, then asks you to approve it. Read it before you
accept. It needs an interactive terminal.

The hooks run the `NATIVE_LINTERS` of `.mega-linter.yml`. CI runs every linter.

The hooks do not read the shared configuration that `.mega-linter.yml` extends,
because it is a remote file: their result can differ from CI.
