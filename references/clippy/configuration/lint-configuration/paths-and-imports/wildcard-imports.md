# `allowed-wildcard-imports` and `warn-on-all-wildcard-imports`

## `allowed-wildcard-imports`

List of path segments allowed to have wildcard imports.

### Example

```toml
allowed-wildcard-imports = [ "utils", "common" ]
```

### Noteworthy

1. This configuration has no effects if used with `warn_on_all_wildcard_imports = true`.
2. Paths with any segment that containing the word 'prelude'
are already allowed by default.

**Default Value:** `[]`

**Affected lints:**

* [`wildcard_imports`](../../../lint-list/imports-modules-and-visibility/wildcard-imports-lint.md)

## `warn-on-all-wildcard-imports`

Whether to emit warnings on all wildcard imports, including those from `prelude`, from `super` in tests,
or for `pub use` reexports.

**Default Value:** `false`

**Affected lints:**

* [`wildcard_imports`](../../../lint-list/imports-modules-and-visibility/wildcard-imports-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#allowed-wildcard-imports).
