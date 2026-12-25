# Cargo 1.96 (2026-05-28): docs and internal changes

## Documentation

- Clarified `CARGO_TARGET_DIR` doesn't have to be relative
  [#16735](https://github.com/rust-lang/cargo/pull/16735)
- Clarified build script current directory
  [#16703](https://github.com/rust-lang/cargo/pull/16703)
- List the minimum required MSRV for the unstable `public` field in dependencies
  [#16841](https://github.com/rust-lang/cargo/pull/16841)

## Internal

- 🎉 New member crate [`cargo-util-terminal`](https://crates.io/crates/cargo-util-terminal)!
  This contains Cargo's terminal rendering utilities,
  including shell output, styling, and diagnostics reporting.
  It follows Rust's [6-week release process](https://doc.crates.io/contrib/process/release.html#cratesio-publishing).
  [#16809](https://github.com/rust-lang/cargo/pull/16809)
- Use async for registry network operations
  [#16745](https://github.com/rust-lang/cargo/pull/16745)
  [#16752](https://github.com/rust-lang/cargo/pull/16752)
  [#16763](https://github.com/rust-lang/cargo/pull/16763)
- Export public dependencies from internal crates
  [#16819](https://github.com/rust-lang/cargo/pull/16819)
- Pull out hyperlink logic into new `anstyle-hyperlink` package
  [#16749](https://github.com/rust-lang/cargo/pull/16749)
- Pull out term integration into a new `anstyle-progress` package
  [#16757](https://github.com/rust-lang/cargo/pull/16757)
- Let git decide when to run `git gc` instead of manually counting packfiles.
  [#16459](https://github.com/rust-lang/cargo/pull/16459)
- cargo-test-support: strip `RUSTUP_TOOLCHAIN_SOURCE` from test environment
  [#16857](https://github.com/rust-lang/cargo/pull/16857)
- cargo-test-support: Fix `symlink_and_directory` with long target dir paths.
  [#16775](https://github.com/rust-lang/cargo/pull/16775)
- ci: Detect user changes to src/etc/man
  [#16736](https://github.com/rust-lang/cargo/pull/16736)
- ci: update cargo-semver-checks to v0.47.0
  [#16723](https://github.com/rust-lang/cargo/pull/16723)
- Update dependencies.
  [#16685](https://github.com/rust-lang/cargo/pull/16685)
  [#16690](https://github.com/rust-lang/cargo/pull/16690)
  [#16710](https://github.com/rust-lang/cargo/pull/16710)
  [#16716](https://github.com/rust-lang/cargo/pull/16716)
  [#16771](https://github.com/rust-lang/cargo/pull/16771)
  [#16778](https://github.com/rust-lang/cargo/pull/16778)
  [#16786](https://github.com/rust-lang/cargo/pull/16786)
  [#16808](https://github.com/rust-lang/cargo/pull/16808)
  [#16820](https://github.com/rust-lang/cargo/pull/16820)
  [#16825](https://github.com/rust-lang/cargo/pull/16825)
  [#16828](https://github.com/rust-lang/cargo/pull/16828)
  [#16833](https://github.com/rust-lang/cargo/pull/16833)
  [#16859](https://github.com/rust-lang/cargo/pull/16859)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
