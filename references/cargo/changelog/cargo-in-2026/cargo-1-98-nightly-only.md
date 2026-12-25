# Cargo 1.98 (2026-08-20): Nightly only

- 🔥 `-Zmin-publish-age`: New unstable feature for setting the minimum publish
  age used for dependency resolution.
  ([RFC 3923](https://github.com/rust-lang/rfcs/pull/3923))
  [docs](../../cargo-reference/unstable-features/stabilized-and-removed/features-and-resolution.md#min-publish-age)
  [#17012](https://github.com/rust-lang/cargo/pull/17012)
  [#17117](https://github.com/rust-lang/cargo/pull/17117)
  [#17118](https://github.com/rust-lang/cargo/pull/17118)
- 🔥 `-Zhint-msrv`: New flag that passes the package's `rust-version`
  to rustc as `-Zhint-msrv` for MSRV-aware diagnostics
  [docs](../../cargo-reference/unstable-features/compiler-and-profile-settings/hint-msrv.md)
  [#17106](https://github.com/rust-lang/cargo/pull/17106)
- `-Zbindeps`: Remove compat mode from artifacts
  [#17016](https://github.com/rust-lang/cargo/pull/17016)
- `-Zbuild-dir-new-layout`: Fixed `Compilation::deps_output` keeping only the
  last dependency, which could miss search paths when depending on multiple dylibs.
  [#17164](https://github.com/rust-lang/cargo/pull/17164)
- rustdoc-output-format: Add `--output-format=json` to `cargo doc` as an unstable option
  [#17025](https://github.com/rust-lang/cargo/pull/17025)
- `-Zcargo-lints`: Remove sometimes-invalid removal suggestions
  [#17139](https://github.com/rust-lang/cargo/pull/17139)
- `-Zcargo-lints`: Support `build.warnings` config for cargo lints
  [#17112](https://github.com/rust-lang/cargo/pull/17112)
- `-Zcargo-lints`: cargo-install runs cargo lints like rustc lints
  [#17107](https://github.com/rust-lang/cargo/pull/17107)
- `-Zcargo-lints`: Give diagnostics the same display path behavior as rustc
  [#17101](https://github.com/rust-lang/cargo/pull/17101)
- `-Zcargo-lints`: Report all errors, in order
  [#17095](https://github.com/rust-lang/cargo/pull/17095)
- `-Zcargo-lints`: Add the `cargo::default` group
  [#17033](https://github.com/rust-lang/cargo/pull/17033)
- `-Zcargo-lints`: Report summaries for unused_deps
  [#17034](https://github.com/rust-lang/cargo/pull/17034)
- `-Zcargo-lints`: Report deferred diagnostics like other diagnostics
  [#16994](https://github.com/rust-lang/cargo/pull/16994)
- `-Zcargo-lints`: Simplify adding of new diagnostics
  [#17008](https://github.com/rust-lang/cargo/pull/17008)
  [#17015](https://github.com/rust-lang/cargo/pull/17015)
  [#17019](https://github.com/rust-lang/cargo/pull/17019)
- `-Zcargo-lints`: Add a false-positive example solution for `missing_lints_inheritance`
  [#17147](https://github.com/rust-lang/cargo/pull/17147)
- `-Zcargo-lints`: Reduce the superfluous whitespace by grouping bullet items
  [#17146](https://github.com/rust-lang/cargo/pull/17146)
- `-Zscript`: Add edition for scripts anytime we mutate the manifest
  [#17038](https://github.com/rust-lang/cargo/pull/17038)
- `-Zfine-grain-locking`: `LockManager` uses an OS-aware flock shim
  [#17128](https://github.com/rust-lang/cargo/pull/17128)
- `-Zhost-config`: Don't apply `[target.'cfg(...)']` config to host artifacts
  [#17123](https://github.com/rust-lang/cargo/pull/17123)
  [#17198](https://github.com/rust-lang/cargo/pull/17198)
  [#17211](https://github.com/rust-lang/cargo/pull/17211)
- `-Ztrim-paths`: Emit `CARGO_TRIM_PATHS_REMAP` env var for build scripts,
  so they can forward remap pairs to compilers embedding local paths
  [#17104](https://github.com/rust-lang/cargo/pull/17104)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
