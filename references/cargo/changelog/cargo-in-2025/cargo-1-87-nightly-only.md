# Cargo 1.87 (2025-05-15): Nightly only

- 🔥 cargo-package: add unstable `--message-format` flag. The flag is providing
  an alternative JSON output format for file listing of the `--list` flag.
  ([docs](../../cargo-reference/unstable-features/output-and-reports/build-analysis-timings-and-messages.md#package-message-format))
  [#15311](https://github.com/rust-lang/cargo/pull/15311)
  [#15354](https://github.com/rust-lang/cargo/pull/15354)
- 🔥 `build-dir`: the `build.build-dir` config option to set the directory where
  intermediate build artifacts will be stored.
  Intermediate artifacts are produced by Rustc/Cargo during the build process.
  ([docs](../../cargo-reference/unstable-features/stabilized-and-removed/build-output-and-directories.md#build-dir))
  [#15104](https://github.com/rust-lang/cargo/pull/15104)
  [#15236](https://github.com/rust-lang/cargo/pull/15236)
  [#15334](https://github.com/rust-lang/cargo/pull/15334)
- 🔥 `-Zsbom`: The `build.sbom` config allows to generate so-called SBOM
  pre-cursor files alongside each compiled artifact.
  ([RFC 3553](https://github.com/rust-lang/rfcs/pull/3553))
  ([docs](../../cargo-reference/unstable-features/output-and-reports/build-data-for-other-tools.md#sbom))
  [#13709](https://github.com/rust-lang/cargo/pull/13709)
- 🔥 `-Zpublic-dependency`: new `--depth public` value for `cargo tree` to
  display public dependencies.
  [#15243](https://github.com/rust-lang/cargo/pull/15243)
- `-Zscript`: Handle more frontmatter parsing corner cases
  [#15187](https://github.com/rust-lang/cargo/pull/15187)
- `-Zpackage-workspace`: Fix lookups to capitalized workspace member's index entry
  [#15216](https://github.com/rust-lang/cargo/pull/15216)
- `-Zpackage-workspace`: Register workspace member renames in overlay
  [#15228](https://github.com/rust-lang/cargo/pull/15228)
- `-Zpackage-workspace`: Ensure we can package directories ending with '.rs'
  [#15240](https://github.com/rust-lang/cargo/pull/15240)
- `native-completions`: add completions for `--profile`
  [#15308](https://github.com/rust-lang/cargo/pull/15308)
- `native-completions`: add completions for aliases
  [#15319](https://github.com/rust-lang/cargo/pull/15319)
- `native-completions`: add completions for `cargo add --path`
  [#15288](https://github.com/rust-lang/cargo/pull/15288)
- `native-completions`: add completions for `--manifest-path`
  [#15225](https://github.com/rust-lang/cargo/pull/15225)
- `native-completions`: add completions for `--lockfile-path`
  [#15238](https://github.com/rust-lang/cargo/pull/15238)
- `native-completions`: add completions for `cargo install --path`
  [#15266](https://github.com/rust-lang/cargo/pull/15266)
- `native-completions`: add completions fro `+<toolchain>`
  [#15301](https://github.com/rust-lang/cargo/pull/15301)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
