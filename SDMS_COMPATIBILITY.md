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
