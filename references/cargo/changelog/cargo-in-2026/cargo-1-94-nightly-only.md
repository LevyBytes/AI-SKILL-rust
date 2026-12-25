# Cargo 1.94 (2026-03-05): Nightly only

- 🔥 `-Zany-build-script-metadata`: Allow any build script to emit `cargo::metadata=KEY=VALUE`
  and expose it to dependents via `CARGO_DEP_<name>_<key>` environment variables.
  [docs](../../cargo-reference/unstable-features/build-scripts-and-host/any-build-script-metadata.md)
  [#16436](https://github.com/rust-lang/cargo/pull/16436)
  [#16486](https://github.com/rust-lang/cargo/pull/16486)
  [#16489](https://github.com/rust-lang/cargo/pull/16489)
  [#16494](https://github.com/rust-lang/cargo/pull/16494)
  [#16496](https://github.com/rust-lang/cargo/pull/16496)
- `timings`: Remove `--timings=<FMT>` optional format values.
  The `-Zbuild-analysis` logging is now the recommended approach for machine-readable timing data.
  Use the unstable `cargo report timings` to generate HTML reports.
  [#16420](https://github.com/rust-lang/cargo/pull/16420)
- `-Zlockfile-path`: Add new `resolver.lockfile-path` config to replace CLI `--lockfile-path` option.
  `--lockfile-path` CLI option will be removed in a future release.
  [#16510](https://github.com/rust-lang/cargo/pull/16510)
- `-Zbuild-analysis`: new `cargo report rebuilds` command to analyze rebuild
  reasons from previous sessions.
  [#16408](https://github.com/rust-lang/cargo/pull/16408)
  [#16456](https://github.com/rust-lang/cargo/pull/16456)
- `-Zbuild-analysis`: new `cargo report sessions` command to list build session IDs.
  [#16428](https://github.com/rust-lang/cargo/pull/16428)
- `-Zbuild-analysis`: new `cargo report timings` command for HTML replay.
  [#16346](https://github.com/rust-lang/cargo/pull/16346)
  [#16350](https://github.com/rust-lang/cargo/pull/16350)
  [#16352](https://github.com/rust-lang/cargo/pull/16352)
  [#16377](https://github.com/rust-lang/cargo/pull/16377)
  [#16378](https://github.com/rust-lang/cargo/pull/16378)
  [#16382](https://github.com/rust-lang/cargo/pull/16382)
  [#16390](https://github.com/rust-lang/cargo/pull/16390)
  [#16414](https://github.com/rust-lang/cargo/pull/16414)
  [#16441](https://github.com/rust-lang/cargo/pull/16441)
  [#16448](https://github.com/rust-lang/cargo/pull/16448)
  [#16485](https://github.com/rust-lang/cargo/pull/16485)
  [#16490](https://github.com/rust-lang/cargo/pull/16490)
- `-Zbuild-dir`: implement fine-grained unit-level locking for build cache.
  [#16155](https://github.com/rust-lang/cargo/pull/16155)
- `-Zbuild-dir-new-layout`: move build script binaries to `deps` directory.
  [#16515](https://github.com/rust-lang/cargo/pull/16515)
- `-Zbuild-dir-new-layout`: do not create `examples` dir when using new layout.
  [#16514](https://github.com/rust-lang/cargo/pull/16514)
- `-Zbuild-dir-new-layout`: remove hashes from bins in new layout.
  [#16351](https://github.com/rust-lang/cargo/pull/16351)
- `-Zbuild-dir-new-layout`: use unit_id, not pkg hash, for bin/lib pkg_dirs.
  [#16345](https://github.com/rust-lang/cargo/pull/16345)
- `-Zbuild-dir-new-layout`: include all search paths with new build layout.
  [#16348](https://github.com/rust-lang/cargo/pull/16348)
- `-Zcargo-lints`: add Clippy-like lint groups.
  [#16464](https://github.com/rust-lang/cargo/pull/16464)
- `-Zcargo-lints`: new `implicit_minimum_version_req` lint.
  [#16321](https://github.com/rust-lang/cargo/pull/16321)
- `-Zno-embed-metadata`: invalidate the whole build cache when the flag changes.
  [#16513](https://github.com/rust-lang/cargo/pull/16513)
- `-Zsbom`: don't set `CARGO_SBOM_PATH` when empty.
  [#16419](https://github.com/rust-lang/cargo/pull/16419)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
