# Cargo 1.47 (2020-10-08): Nightly only

- Added support for `-Z terminal-width` which tells `rustc` the width of the
  terminal so that it can format diagnostics better.
  [docs](../../cargo-reference/unstable-features/stabilized-and-removed/build-output-and-directories.md#terminal-width)
  [#8427](https://github.com/rust-lang/cargo/pull/8427)
- Added ability to configure `-Z` unstable flags in config files via the
  `[unstable]` table.
  [docs](../../cargo-reference/unstable-features/enabling-unstable-features.md)
  [#8393](https://github.com/rust-lang/cargo/pull/8393)
- Added `-Z build-std-features` flag to set features for the standard library.
  [docs](../../cargo-reference/unstable-features/compiler-and-profile-settings/build-std.md#build-std-features)
  [#8490](https://github.com/rust-lang/cargo/pull/8490)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
