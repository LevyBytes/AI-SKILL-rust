# `build.dep-info-basedir`: relative paths in dep-info files

* Type: string (path)
* Default: none
* Environment: `CARGO_BUILD_DEP_INFO_BASEDIR`

Strips the given path prefix from [dep
info](../../dep-info-files.md) file paths. This config setting
is intended to convert absolute paths to relative paths for tools that require
relative paths.

The setting itself is a config-relative path. So, for example, a value of
`"."` would strip all paths starting with the parent directory of the `.cargo`
directory.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#builddep-info-basedir).
