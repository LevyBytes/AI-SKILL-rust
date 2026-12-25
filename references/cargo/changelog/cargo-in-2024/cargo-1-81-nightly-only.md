# Cargo 1.81 (2024-09-05): Nightly only

- 🔥 `update-breaking`: Add `--breaking` to `cargo update`,
  allowing upgrading dependencies to breaking versions.
  [docs](../../cargo-reference/unstable-features/stabilized-and-removed/features-and-resolution.md#update-breaking)
  [#13979](https://github.com/rust-lang/cargo/pull/13979)
  [#14047](https://github.com/rust-lang/cargo/pull/14047)
  [#14049](https://github.com/rust-lang/cargo/pull/14049)
- `--artifact-dir`: Rename `--out-dir` to `--artifact-dir`.
  The `--out-dir` flag is kept for compatibility
  and may be removed when the feature gets stabilized.
  [#13809](https://github.com/rust-lang/cargo/pull/13809)
- `edition2024`: Ensure unused optional dependencies fire for shadowed dependencies.
  [#14028](https://github.com/rust-lang/cargo/pull/14028)
- `edition2024`: Address problems with implicit -> explicit feature migration
  [#14018](https://github.com/rust-lang/cargo/pull/14018)
- `-Zcargo-lints`: Add `unknown_lints` to lints list.
  [#14024](https://github.com/rust-lang/cargo/pull/14024)
- `-Zcargo-lints`: Add tooling to document lints.
  [#14025](https://github.com/rust-lang/cargo/pull/14025)
- `-Zcargo-lints`: Keep lints updated and sorted.
  [#14030](https://github.com/rust-lang/cargo/pull/14030)
- `-Zconfig-include`: Allow enabling `config-include` feature in config.
  [#14196](https://github.com/rust-lang/cargo/pull/14196)
- `-Zpublic-dependency`: remove some legacy public dependency code from the resolver
  [#14090](https://github.com/rust-lang/cargo/pull/14090)
- `-Ztarget-applies-to-host`: Pass rustflags to artifacts built with implicit targets when using target-applies-to-host
  [#13900](https://github.com/rust-lang/cargo/pull/13900)
  [#14201](https://github.com/rust-lang/cargo/pull/14201)
- cargo-update: Track the behavior of `--precise <prerelease>`.
  [#14013](https://github.com/rust-lang/cargo/pull/14013)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
