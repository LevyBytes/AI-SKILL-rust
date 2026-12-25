# Cargo 1.91 (2025-10-30): Nightly only

- 🔥 `-Zsection-timings` extend the output of `cargo build --timings`. It tells
  rustc to produce timings of individual compilation sections, which will be
  then displayed in the timings HTML/JSON output.
  ([docs](../../cargo-reference/unstable-features/output-and-reports/build-analysis-timings-and-messages.md#section-timings))
  [#15780](https://github.com/rust-lang/cargo/pull/15780)
  [#15923](https://github.com/rust-lang/cargo/pull/15923)
- 🔥 `-Zbuild-dir-new-layout` enables the new build-dir filesystem layout, which
  unblocks work towards caching and locking improvements.
  ([docs](../../cargo-reference/unstable-features/stabilized-and-removed/build-output-and-directories.md#build-dir-new-layout))
  ([project goal](https://rust-lang.github.io/rust-project-goals/2025h2/cargo-build-dir-layout.html))
  [#15848](https://github.com/rust-lang/cargo/pull/15848)
- 🔥 `-Zbuild-analysis` records and persists detailed build metrics (timings, rebuild reasons, etc.)
  across runs, with new commands to query past builds.
  ([docs](../../cargo-reference/unstable-features/output-and-reports/build-analysis-timings-and-messages.md#build-analysis))
  ([project goal](https://rust-lang.github.io/rust-project-goals/2025h2/cargo-build-analysis.html))
  [#15845](https://github.com/rust-lang/cargo/pull/15845)
- `multiple-build-scripts`:  Accessing each build script's `OUT_DIR` and in the
  correct order
  [#15776](https://github.com/rust-lang/cargo/pull/15776)
- `-Zcargo-lints`: Linting system infra improvement
  [#15865](https://github.com/rust-lang/cargo/pull/15865)
- `-Zscript`: Cover some frontmatter corner cases
  [#15886](https://github.com/rust-lang/cargo/pull/15886)
- `-Zscript`: Match test updates in rustc
  [#15878](https://github.com/rust-lang/cargo/pull/15878)
- `-Zscript`: Switch frontmatter tests to end-to-end
  [#15899](https://github.com/rust-lang/cargo/pull/15899)
- `-Zscript`: Report script manifest errors for the right line number
  [#15927](https://github.com/rust-lang/cargo/pull/15927)
- `-Zscript`: Pull out as a dedicated mod
  [#15914](https://github.com/rust-lang/cargo/pull/15914)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
