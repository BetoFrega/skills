# Plugin evals

Each directory is one request that a user could type, with the files it needs and the
checks its result must pass. [`claude plugin eval`][docs] runs each request with and
without this plugin, so the difference between the two scores is what the skills add.

Run them from the repository root, on a machine where `claude` is signed in. Every run
spends tokens. Start with one case to see its cost:

```bash
claude plugin eval . --trust-plugin --scaffold --allow-tools Bash Write Edit \
  --no-publish --runs 1 --max-cost-usd 5 --case short-answer
```

Drop `--case` to run all of them, and raise `--max-cost-usd` and `--runs` to match. The
report goes to `evals/results/`, which Git ignores.

[docs]: https://code.claude.com/docs/en/plugin-evals
