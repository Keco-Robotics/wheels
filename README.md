# keco's wheels

Wheels of PyPI packages that PyPI has none of for a machine keco runs on (pyamg on Linux ARM), built here from
PyPI's own source distribution by GitHub Actions, and an index uv reads with `--find-links`:

    https://keco-robotics.github.io/wheels/index.html

The index lists PyPI's files for each version beside keco's, so a lock made against it keeps PyPI's URL wherever
PyPI has a file and names a release of this repository only where it has none.

To add one: a `[[package]]` in `wheels.toml` (its version, its sdist's sha256, and cibuildwheel's selector for
what to build), pushed to main.
