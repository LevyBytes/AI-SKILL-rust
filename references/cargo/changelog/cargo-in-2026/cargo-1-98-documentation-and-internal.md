# Cargo 1.98 (2026-08-20): docs and internal changes

## Documentation

- contrib: Provide jumping off points for writing diagnostics and passes
  [#17090](https://github.com/rust-lang/cargo/pull/17090)
- guide: Use fresh `actions/checkout` version in GitHub Actions examples
  [#17087](https://github.com/rust-lang/cargo/pull/17087)
- Clarified on crate removal according to RFC 3660
  [#17036](https://github.com/rust-lang/cargo/pull/17036)

## Internal

- Add funding links to the repository
  [#17103](https://github.com/rust-lang/cargo/pull/17103)
- Keep file locking working on Solaris by switching to `fcntl`,
  as std no longer provides `File::lock` support there.
  [#17110](https://github.com/rust-lang/cargo/pull/17110)
- Move yank policy to the resolver layer
  [#17014](https://github.com/rust-lang/cargo/pull/17014)
  [#17083](https://github.com/rust-lang/cargo/pull/17083)
  [#17091](https://github.com/rust-lang/cargo/pull/17091)
  [#17092](https://github.com/rust-lang/cargo/pull/17092)
- Fix Cargo compilation for Redox OS due to a wrong constant type
  [#17064](https://github.com/rust-lang/cargo/pull/17064)
- cargo-util-schemas: bump to 0.14.2 to fix SemVer-breaking change
  [#17048](https://github.com/rust-lang/cargo/pull/17048)
- cargo-util-schemas: Break out `RegistryConfig` and `crate_url`
  for interpreting `RegistryConfig::dl`
  [#17011](https://github.com/rust-lang/cargo/pull/17011)
- cargo-test-support: Improved the error messages when `rustc -V` fails
  [#17108](https://github.com/rust-lang/cargo/pull/17108)
- cargo-test-support: Don't hang on macOS with a custom man pager
  [#17151](https://github.com/rust-lang/cargo/pull/17151)
- test: Fix flaky test `sparse_blocking_count`
  [#17130](https://github.com/rust-lang/cargo/pull/17130)
- test: Skip dwp uplift test without packed debuginfo
  [#17127](https://github.com/rust-lang/cargo/pull/17127)
- test: Show some odd `--precise` cases
  [#17082](https://github.com/rust-lang/cargo/pull/17082)
  [#17119](https://github.com/rust-lang/cargo/pull/17119)
- test: `cargo install --path` honors MSRV
  [#17102](https://github.com/rust-lang/cargo/pull/17102)
- test: correctly attribute network/non-network tests
  [#17027](https://github.com/rust-lang/cargo/pull/17027)
  [#17017](https://github.com/rust-lang/cargo/pull/17017)
- test: Avoid compiling where possible
  [#17007](https://github.com/rust-lang/cargo/pull/17007)
- Update dependencies.
  [#17001](https://github.com/rust-lang/cargo/pull/17001)
  [#17041](https://github.com/rust-lang/cargo/pull/17041)
  [#17054](https://github.com/rust-lang/cargo/pull/17054)
  [#17057](https://github.com/rust-lang/cargo/pull/17057)
  [#17058](https://github.com/rust-lang/cargo/pull/17058)
  [#17059](https://github.com/rust-lang/cargo/pull/17059)
  [#17060](https://github.com/rust-lang/cargo/pull/17060)
  [#17063](https://github.com/rust-lang/cargo/pull/17063)
  [#17121](https://github.com/rust-lang/cargo/pull/17121)
  [#17152](https://github.com/rust-lang/cargo/pull/17152)
  [#17155](https://github.com/rust-lang/cargo/pull/17155)
  [#17156](https://github.com/rust-lang/cargo/pull/17156)
  [#17157](https://github.com/rust-lang/cargo/pull/17157)
  [#17158](https://github.com/rust-lang/cargo/pull/17158)
  [#17115](https://github.com/rust-lang/cargo/pull/17115)
  [#17159](https://github.com/rust-lang/cargo/pull/17159)
  [#17160](https://github.com/rust-lang/cargo/pull/17160)
  [#17162](https://github.com/rust-lang/cargo/pull/17162)
  [#17163](https://github.com/rust-lang/cargo/pull/17163)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
