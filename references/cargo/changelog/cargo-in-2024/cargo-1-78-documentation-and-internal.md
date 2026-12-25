# Cargo 1.78 (2024-05-02): docs and internal changes

## Documentation

- cargo-fetch: hide `cargo-fetch` recursive link in `--offline` man page.
  [#13364](https://github.com/rust-lang/cargo/pull/13364)
- cargo-install: `--list` option description starting with uppercase
  [#13344](https://github.com/rust-lang/cargo/pull/13344)
- cargo-vendor: clarify vendored sources as read-only and ways to modify them
  [#13512](https://github.com/rust-lang/cargo/pull/13512)
- build-script: clarification of build script metadata set via `cargo::metadata=KEY=VALUE`.
  [#13436](https://github.com/rust-lang/cargo/pull/13436)
- Clarify the `version` field in `[package]` is optional in Cargo.toml
  [#13390](https://github.com/rust-lang/cargo/pull/13390)
- Improve "Registry Authentication" docs
  [#13351](https://github.com/rust-lang/cargo/pull/13351)
- Improve "Specifying Dependencies" docs
  [#13341](https://github.com/rust-lang/cargo/pull/13341)
- Remove `package.documentation` from the “before publishing” list.
  [#13398](https://github.com/rust-lang/cargo/pull/13398)

## Internal

- 🎉 Integrated tracing-chrome as a basic profiler for Cargo itself.
  [docs](https://doc.crates.io/contrib/tests/profiling.html)
  [#13399](https://github.com/rust-lang/cargo/pull/13399)
  [#13551](https://github.com/rust-lang/cargo/pull/13551)
- Updated to `gix` 0.58.0
  [#13380](https://github.com/rust-lang/cargo/pull/13380)
- Updated to `git2` 0.18.2
  [#13412](https://github.com/rust-lang/cargo/pull/13412)
- Updated to `jobserver` 0.1.28
  [#13419](https://github.com/rust-lang/cargo/pull/13419)
- Updated to `supports-hyperlinks` 3.0.0
  [#13511](https://github.com/rust-lang/cargo/pull/13511)
- Updated to `rusqlite` 0.31.0
  [#13510](https://github.com/rust-lang/cargo/pull/13510)
- bump-check: use symmetric difference when comparing source code
    [#13581](https://github.com/rust-lang/cargo/pull/13581)
- bump-check: include rustfix and cargo-util-schemas
    [#13421](https://github.com/rust-lang/cargo/pull/13421)
- ci: enable m1 runner
  [#13377](https://github.com/rust-lang/cargo/pull/13377)
- ci: Ensure lockfile is respected during MSRV testing via `cargo-hack`.
  [#13523](https://github.com/rust-lang/cargo/pull/13523)
- cargo-util-schemas: Consistently compare MSRVs via `RustVersion::is_compatible_with`.
  [#13537](https://github.com/rust-lang/cargo/pull/13537)
- console: Use new fancy `anstyle` API
  [#13368](https://github.com/rust-lang/cargo/pull/13368)
  [#13562](https://github.com/rust-lang/cargo/pull/13562)
- fingerprint: remove unnecessary Option in `Freshness::Dirty`
  [#13361](https://github.com/rust-lang/cargo/pull/13361)
- fingerprint: abstract `std::fs` away from on-disk index cache
  [#13515](https://github.com/rust-lang/cargo/pull/13515)
- mdman: Updated to `pulldown-cmark` 0.10.0
  [#13517](https://github.com/rust-lang/cargo/pull/13517)
- refactor: Renamed `Config` to `GlobalContext`
  [#13409](https://github.com/rust-lang/cargo/pull/13409)
  [#13486](https://github.com/rust-lang/cargo/pull/13486)
  [#13506](https://github.com/rust-lang/cargo/pull/13506)
- refactor: Removed unused `sysroot_host_libdir`.
  [#13468](https://github.com/rust-lang/cargo/pull/13468)
- refactor: Expose source/spans to Manifest for emitting lints
  [#13593](https://github.com/rust-lang/cargo/pull/13593)
- refactor: Flatten manifest parsing
  [#13589](https://github.com/rust-lang/cargo/pull/13589)
- refactor: Make lockfile diffing/printing more reusable
  [#13564](https://github.com/rust-lang/cargo/pull/13564)
- test: Updated to `snapbox` 0.5.0
  [#13441](https://github.com/rust-lang/cargo/pull/13441)
- test: Verify terminal styling via snapbox's `term-svg` feature.
  [#13461](https://github.com/rust-lang/cargo/pull/13461)
  [#13465](https://github.com/rust-lang/cargo/pull/13465)
  [#13520](https://github.com/rust-lang/cargo/pull/13520)
- test: Ensure `nonzero_exit_code` test isn't affected by developers `RUST_BACKTRACE` setting
  [#13385](https://github.com/rust-lang/cargo/pull/13385)
- test: Add tests for using worktrees.
  [#13567](https://github.com/rust-lang/cargo/pull/13567)
- test: Fix old_cargos tests
  [#13435](https://github.com/rust-lang/cargo/pull/13435)
- test: Fixed tests due to changes in rust-lang/rust.
  [#13362](https://github.com/rust-lang/cargo/pull/13362)
  [#13382](https://github.com/rust-lang/cargo/pull/13382)
  [#13415](https://github.com/rust-lang/cargo/pull/13415)
  [#13424](https://github.com/rust-lang/cargo/pull/13424)
  [#13444](https://github.com/rust-lang/cargo/pull/13444)
  [#13455](https://github.com/rust-lang/cargo/pull/13455)
  [#13464](https://github.com/rust-lang/cargo/pull/13464)
  [#13466](https://github.com/rust-lang/cargo/pull/13466)
  [#13469](https://github.com/rust-lang/cargo/pull/13469)
- test: disable lldb test as it requires privileges to run on macOS
  [#13416](https://github.com/rust-lang/cargo/pull/13416)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
