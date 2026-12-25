# Cargo 1.99 (2026-10-01): docs and internal changes

## Documentation

- Add recommended structure to members field in workspace chapter.
  [#17166](https://github.com/rust-lang/cargo/pull/17166)
- Make room for the new `debug` profile by clarifying the behavior around `test` and `bench` profiles.
  [#17213](https://github.com/rust-lang/cargo/pull/17213)
- Add missing config env variables
  [#17345](https://github.com/rust-lang/cargo/pull/17345)
- cargo-fetch: remove cargo-prefetch reference
  [#16568](https://github.com/rust-lang/cargo/pull/16568)
- cargo-install: Move `--debug` to Compilation options
  [#17199](https://github.com/rust-lang/cargo/pull/17199)
- cargo-report: Add missing entry for `cargo report future-incompatibilities`
  [#17188](https://github.com/rust-lang/cargo/pull/17188)

## Internal

- Clarify the name of the remote git registry
  [#17240](https://github.com/rust-lang/cargo/pull/17240)
- Move sysroot lookup to GlobalContext
  [#17276](https://github.com/rust-lang/cargo/pull/17276)
- Flatten Cargo's own package layout
  [#17230](https://github.com/rust-lang/cargo/pull/17230)
  [#17231](https://github.com/rust-lang/cargo/pull/17231)
  [#17233](https://github.com/rust-lang/cargo/pull/17233)
- Make `__CARGO_TEST_FORCE_ARGFILE` available in distributed builds
  [#17293](https://github.com/rust-lang/cargo/pull/17293)
- cargo-util-schemas: Fix `TomlDebugInfo` enum variants not being renamed
  [#17202](https://github.com/rust-lang/cargo/pull/17202)
- ci: Use a 3-day minimum release age
  [#17346](https://github.com/rust-lang/cargo/pull/17346)
- ci: remove stale libsecret packages
  [#17229](https://github.com/rust-lang/cargo/pull/17229)
- ci: dogfood `build.warnings`
  [#17195](https://github.com/rust-lang/cargo/pull/17195)
- test: exercise multi git revision lockfile
  [#17279](https://github.com/rust-lang/cargo/pull/17279)
- test: Explicitly test for git injection attacks
  [#17253](https://github.com/rust-lang/cargo/pull/17253)
- Update dependencies.
  [#17192](https://github.com/rust-lang/cargo/pull/17192)
  [#17225](https://github.com/rust-lang/cargo/pull/17225)
  [#17237](https://github.com/rust-lang/cargo/pull/17237)
  [#17259](https://github.com/rust-lang/cargo/pull/17259)
  [#17290](https://github.com/rust-lang/cargo/pull/17290)
  [#17291](https://github.com/rust-lang/cargo/pull/17291)
  [#17297](https://github.com/rust-lang/cargo/pull/17297)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
