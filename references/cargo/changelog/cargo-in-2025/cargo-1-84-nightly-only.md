# Cargo 1.84 (2025-01-09): Nightly only

- The unstable environment variable `CARGO_RUSTC_CURRENT_DIR` has been removed.
  [#14799](https://github.com/rust-lang/cargo/pull/14799)
- 🔥 Cargo now includes an experimental JSON Schema file for `Cargo.toml` in the source code.
  It helps external tools validate or auto-complete the schema of the manifest.
  ([manifest.schema.json](https://github.com/rust-lang/cargo/blob/master/crates/cargo-util-schemas/manifest.schema.json))
  [#14683](https://github.com/rust-lang/cargo/pull/14683)
- 🔥 `Zroot-dir`: A new unstable `-Zroot-dir` flag to configure the path from
  which rustc should be invoked.
  ([docs](../../cargo-reference/unstable-features/output-and-reports/artifact-paths-and-names.md#root-dir))
  [#14752](https://github.com/rust-lang/cargo/pull/14752)
- 🔥 `-Zwarnings`: A new unstable feature to control how Cargo handles warnings
  via the `build.warnings` configuration field.
  ([docs](../../cargo-reference/unstable-features/stabilized-and-removed/configuration-options.md#warnings))
  [#14388](https://github.com/rust-lang/cargo/pull/14388)
  [#14827](https://github.com/rust-lang/cargo/pull/14827)
  [#14836](https://github.com/rust-lang/cargo/pull/14836)
- `edition2024`: Verify 2024 edition / resolver=3 doesn't affect resolution
  [#14724](https://github.com/rust-lang/cargo/pull/14724)
- `native-completions`: Include descriptions in zsh
  [#14726](https://github.com/rust-lang/cargo/pull/14726)
- `-Zbindeps`: Fix panic when running cargo tree on a package with a cross compiled bindep
  [#14593](https://github.com/rust-lang/cargo/pull/14593)
- `-Zbindeps`: download targeted transitive deps of with artifact deps' target platform
  [#14723](https://github.com/rust-lang/cargo/pull/14723)
- `-Zbuild-std`: Remove the requirement for `--target`.
  [#14317](https://github.com/rust-lang/cargo/pull/14317)
- `-Zpackage-workspace`: Support package selection options, such as `--exclude`,
  in `cargo publish`
  [#14659](https://github.com/rust-lang/cargo/pull/14659)
- `-Zscript`: Remove support for accepting `Cargo.toml`.
  [#14670](https://github.com/rust-lang/cargo/pull/14670)
- `-Zscript`: Change config paths to only check `CARGO_HOME`
  [#14749](https://github.com/rust-lang/cargo/pull/14749)
- `-Zscript`: Update the frontmatter parser for RFC 3503.
  [#14792](https://github.com/rust-lang/cargo/pull/14792)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
