# Cargo 1.86 (2025-04-03): docs and internal changes

## Documentation

- Document that Cargo automatically registers variables used in the `env!`
  macro to trigger rebuilds since 1.46.
  [#15062](https://github.com/rust-lang/cargo/pull/15062)
- Move the changelog to The Cargo Book.
  [#15119](https://github.com/rust-lang/cargo/pull/15119)
  [#15123](https://github.com/rust-lang/cargo/pull/15123)
  [#15142](https://github.com/rust-lang/cargo/pull/15142)
- Note `package.authors` is deprecated.
  [#15068](https://github.com/rust-lang/cargo/pull/15068)
- Fix the wrong grammar of a Package Id Specification.
  [#15049](https://github.com/rust-lang/cargo/pull/15049)
- Fix the inverted logic about MSRV
  [#15044](https://github.com/rust-lang/cargo/pull/15044)
- cargo-metadata: Fix description of the `"root"` field.
  [#15182](https://github.com/rust-lang/cargo/pull/15182)
- cargo-package: note the lock file is always included.
  [#15067](https://github.com/rust-lang/cargo/pull/15067)
- contrib: Start guidelines for schema design.
  [#15037](https://github.com/rust-lang/cargo/pull/15037)

## Internal

- Don't use `libc::LOCK_*` on Solaris.
  [#15143](https://github.com/rust-lang/cargo/pull/15143)
- Clean up field -> env var handling.
  [#15008](https://github.com/rust-lang/cargo/pull/15008)
- Simplify SourceID Ord/Eq.
  [#14980](https://github.com/rust-lang/cargo/pull/14980)
  [#15103](https://github.com/rust-lang/cargo/pull/15103)
- Add manual Hash impl for SourceKind and document the reason.
  [#15029](https://github.com/rust-lang/cargo/pull/15029)
- ci: allow Windows reserved names in CI
  [#15135](https://github.com/rust-lang/cargo/pull/15135)
- cargo-test-macro: Remove condition on `RUSTUP_WINDOWS_PATH_ADD_BIN`
  [#15017](https://github.com/rust-lang/cargo/pull/15017)
- resolver: Simplify backtrack
  [#15150](https://github.com/rust-lang/cargo/pull/15150)
- resolver: Small cleanups
  [#15040](https://github.com/rust-lang/cargo/pull/15040)
- test: Clean up shallow fetch tests
  [#15002](https://github.com/rust-lang/cargo/pull/15002)
- test: Fix `https::self_signed_should_fail` for macOS
  [#15016](https://github.com/rust-lang/cargo/pull/15016)
- test: Fix benchsuite issue with newer versions of git
  [#15069](https://github.com/rust-lang/cargo/pull/15069)
- test: Fix shared_std_dependency_rebuild running on Windows
  [#15111](https://github.com/rust-lang/cargo/pull/15111)
- test: Update tests to fix nightly errors
  [#15110](https://github.com/rust-lang/cargo/pull/15110)
- test: Remove unused `-C link-arg=-fuse-ld=lld`
  [#15097](https://github.com/rust-lang/cargo/pull/15097)
- test: Remove `unsafe` by using `LazyLock`
  [#15096](https://github.com/rust-lang/cargo/pull/15096)
- test: Remove unnecessary into conversions
  [#15042](https://github.com/rust-lang/cargo/pull/15042)
- test: Fix race condition in panic_abort_tests
  [#15169](https://github.com/rust-lang/cargo/pull/15169)
- Update deny.toml
  [#15164](https://github.com/rust-lang/cargo/pull/15164)
- Update dependencies.
  [#14995](https://github.com/rust-lang/cargo/pull/14995)
  [#14996](https://github.com/rust-lang/cargo/pull/14996)
  [#14998](https://github.com/rust-lang/cargo/pull/14998)
  [#15012](https://github.com/rust-lang/cargo/pull/15012)
  [#15018](https://github.com/rust-lang/cargo/pull/15018)
  [#15041](https://github.com/rust-lang/cargo/pull/15041)
  [#15050](https://github.com/rust-lang/cargo/pull/15050)
  [#15121](https://github.com/rust-lang/cargo/pull/15121)
  [#15128](https://github.com/rust-lang/cargo/pull/15128)
  [#15129](https://github.com/rust-lang/cargo/pull/15129)
  [#15162](https://github.com/rust-lang/cargo/pull/15162)
  [#15163](https://github.com/rust-lang/cargo/pull/15163)
  [#15165](https://github.com/rust-lang/cargo/pull/15165)
  [#15166](https://github.com/rust-lang/cargo/pull/15166)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
