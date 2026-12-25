# `absolute-paths-max-segments` and `absolute-paths-allowed-crates`

## `absolute-paths-max-segments`

The maximum number of segments a path can have before being linted, anything above this will
be linted.

**Default Value:** `2`

**Affected lints:**

* [`absolute_paths`](../../../lint-list/imports-modules-and-visibility/absolute-paths-lint.md)

## `absolute-paths-allowed-crates`

Which crates to allow absolute paths from

**Default Value:** `[]`

**Affected lints:**

* [`absolute_paths`](../../../lint-list/imports-modules-and-visibility/absolute-paths-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#absolute-paths-max-segments).
