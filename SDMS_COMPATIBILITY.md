# SDMS compatibility notes

This CSI-Pacific fork retains seven `BigAutoField` migrations that were applied
to the historical Sport Data Maker Space database but were never released in
the upstream PyPI package. They are part of the recovered schema and must stay
in the package so Django can reproduce and migrate that schema without copying
files into `site-packages`.

The migrations affect primary-key types only. They deliberately retain their
historical migration names and dependencies so existing `django_migrations`
records remain valid.

Do not delete or rename these migrations. Future Django or database upgrades
must test both a clean schema and an import of the recovered SDMS data.

## Packaging metadata

The Django constraint is written as `django = ">=3.2"`, and the package
builds with `poetry-core`. The previous constraint (`^3.2 || >=4.0`), built
with the legacy `poetry` backend, produced the metadata
`django (>=3.2,<4.0 || >=4.0)`, which current pip rejects as invalid, so the
SDMS site could no longer install this fork from a fresh environment. The
built wheel's file list is unchanged by the backend switch.
