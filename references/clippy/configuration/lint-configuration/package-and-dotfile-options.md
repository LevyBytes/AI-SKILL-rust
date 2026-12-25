# Package options: `allowed-dotfiles`, `allowed-duplicate-crates` and `cargo-ignore-publish`

## `allowed-dotfiles`

Additional dotfiles (files or directories starting with a dot) to allow

**Default Value:** `[]`

**Affected lints:**

* [`path_ends_with_ext`](../../lint-list/files-paths-and-processes/path-ends-with-ext-lint.md)

## `allowed-duplicate-crates`

A list of crate names to allow duplicates of

**Default Value:** `[]`

**Affected lints:**

* [`multiple_crate_versions`](../../lint-list/cargo-manifests/multiple-crate-versions-lint.md)

## `cargo-ignore-publish`

For internal testing only, ignores the current `publish` settings in the Cargo manifest.

**Default Value:** `false`

**Affected lints:**

* [`cargo_common_metadata`](../../lint-list/cargo-manifests/cargo-common-metadata-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#allowed-dotfiles).
