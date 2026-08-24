# pyconfig-demo

A tiny Python config service — the **Python** demo target for the
[Licence to Patch](https://github.com/mayankpande88/licence-to-patch) agent.
It's the pip counterpart to the Go `azmetrics-demo`.

## The landmine

Pinned to `PyYAML==5.3`. `app.load_config` calls `yaml.load(text)` **without an
explicit `Loader`**:

- In PyYAML **5.3** this works (it only warns).
- In PyYAML **6.0** the `Loader` argument became required, so the same call raises
  `TypeError: load() missing 1 required positional argument: 'Loader'` at runtime.

Bumping PyYAML 5.3 → 6.0 therefore breaks `load_config` — but:

- **The code still imports.** No syntax or import error.
- **The tests stay green.** `test_app.py` covers `config_value`, never `load_config`,
  so it never exercises `yaml.load`. CI passes on both versions.

So a grouped Dependabot PR that bumps PyYAML here is green, and unsafe. Only reading
what actually changed between the versions (and noticing the untested call site)
catches it before production.

```
pip install -r requirements.txt && pytest    # green on 5.3 and on 6.0
python -c "import app; app.load_config('a: 1')"   # works on 5.3, TypeError on 6.0
```

Rebuilt clean-room from public packages. Not derived from any private codebase.
