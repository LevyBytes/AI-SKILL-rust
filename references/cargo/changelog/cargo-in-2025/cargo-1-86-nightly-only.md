# Cargo 1.86 (2025-04-03): Nightly only

- 🔥 `-Z feature-unification`: This new unstable flag enables the
  `resolver.feature-unification` configuration option to control how features
  are unified across a workspace.
  ([RFC 3529](https://github.com/rust-lang/rfcs/blob/master/text/3692-feature-unification.md))
  ([docs](../../cargo-reference/unstable-features/dependencies-and-features/feature-unification.md))
  [#15157](https://github.com/rust-lang/cargo/pull/15157)
- cargo-util-schemas: Correct and update the JSON Schema
  [#15000](https://github.com/rust-lang/cargo/pull/15000)
- cargo-util-schemas: Fix the `[lints]` JSON Schema
  [#15035](https://github.com/rust-lang/cargo/pull/15035)
- cargo-util-schemas: Fix 'metadata' JSON Schema
  [#15033](https://github.com/rust-lang/cargo/pull/15033)
- `cargo rustc --print`: Setup cargo environment for `cargo rustc --print`.
  [#15026](https://github.com/rust-lang/cargo/pull/15026)
- `-Zbuild-std`: parse value as comma-separated list, also extends the behavior
  to `build-std-features`.
  [#15065](https://github.com/rust-lang/cargo/pull/15065)
- `-Zgc`: Make cache tracking resilient to unexpected files.
  [#15147](https://github.com/rust-lang/cargo/pull/15147)
- `-Zscript`: Consolidate creation of SourceId from manifest path
  [#15172](https://github.com/rust-lang/cargo/pull/15172)
- `-Zscript`: Integrate cargo-script logic into main parser
  [#15168](https://github.com/rust-lang/cargo/pull/15168)
- `-Zscript`: add `cargo pkgid` support for cargo-script
  [#14961](https://github.com/rust-lang/cargo/pull/14961)
- `-Zpackage-workspace`: Report all unpublishable packages
  [#15070](https://github.com/rust-lang/cargo/pull/15070)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
