# Cargo 1.89 (2025-08-07): fixes

## Fixed

- Fixed potential deadlock in `CacheState::lock`
  [#15698](https://github.com/rust-lang/cargo/pull/15698)
  [#15699](https://github.com/rust-lang/cargo/pull/15699)
- Fixed the `--manifest-path` arg being ignored in `cargo fix`
  [#15633](https://github.com/rust-lang/cargo/pull/15633)
- When publishing, don't tell people to ctrl-c without knowing consequences.
  [#15632](https://github.com/rust-lang/cargo/pull/15632)
- Added missing `--offline` in shell completions.
  [#15623](https://github.com/rust-lang/cargo/pull/15623)
- cargo-credential-libsecret: load libsecret only once
  [#15295](https://github.com/rust-lang/cargo/pull/15295)
- When failing to find the mtime of a file for rebuild detection, report an explicit reason rather than "stale; unknown reason".
  [#15617](https://github.com/rust-lang/cargo/pull/15617)
- Fixed cargo add overwriting symlinked Cargo.toml files
  [#15281](https://github.com/rust-lang/cargo/pull/15281)
- Vendor files with .rej/.orig suffix
  [#15569](https://github.com/rust-lang/cargo/pull/15569)
- Vendor using direct extraction for registry sources. This should ensure that vendored files now always match the originals.
  [#15514](https://github.com/rust-lang/cargo/pull/15514)
- In the network retry message, use singular "try" for the last retry.
  [#15328](https://github.com/rust-lang/cargo/pull/15328)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#fixed).
