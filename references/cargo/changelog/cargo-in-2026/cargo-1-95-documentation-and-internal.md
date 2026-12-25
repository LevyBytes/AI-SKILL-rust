# Cargo 1.95 (2026-04-16): docs and internal changes

## Documentation

- Improve documentation on reading cfg values with build scripts
  [#16671](https://github.com/rust-lang/cargo/pull/16671)
- Discuss commands and aliases
  [#16581](https://github.com/rust-lang/cargo/pull/16581)
- Remove redundant homepage link
  [#16572](https://github.com/rust-lang/cargo/pull/16572)
- cargo-report: enhance man pages for `cargo report *`
  [#16430](https://github.com/rust-lang/cargo/pull/16430)

## Internal

- Reuse timing metric collection logic between `--timings` and `-Zbuild-analysis`.
  [#16497](https://github.com/rust-lang/cargo/pull/16497)
- Add a test for fingerprint checking when a symlink target changes
  [#16661](https://github.com/rust-lang/cargo/pull/16661)
- Update build-std tests to reflect compiler updates.
  [#16550](https://github.com/rust-lang/cargo/pull/16550)
  [#16551](https://github.com/rust-lang/cargo/pull/16551)
  [#16559](https://github.com/rust-lang/cargo/pull/16559)
  [#16658](https://github.com/rust-lang/cargo/pull/16658)
- Enable triagebot new `[view-all-comments-link]` feature
  [#16629](https://github.com/rust-lang/cargo/pull/16629)
- Increase cache_lock test timeout
  [#16545](https://github.com/rust-lang/cargo/pull/16545)
- cargo-help: snapshot cargo help tests
  [#16626](https://github.com/rust-lang/cargo/pull/16626)
  [#16627](https://github.com/rust-lang/cargo/pull/16627)
- Update dependencies.
  [#16387](https://github.com/rust-lang/cargo/pull/16387)
  [#16538](https://github.com/rust-lang/cargo/pull/16538)
  [#16548](https://github.com/rust-lang/cargo/pull/16548)
  [#16570](https://github.com/rust-lang/cargo/pull/16570)
  [#16578](https://github.com/rust-lang/cargo/pull/16578)
  [#16579](https://github.com/rust-lang/cargo/pull/16579)
  [#16587](https://github.com/rust-lang/cargo/pull/16587)
  [#16589](https://github.com/rust-lang/cargo/pull/16589)
  [#16593](https://github.com/rust-lang/cargo/pull/16593)
  [#16601](https://github.com/rust-lang/cargo/pull/16601)
  [#16613](https://github.com/rust-lang/cargo/pull/16613)
  [#16615](https://github.com/rust-lang/cargo/pull/16615)
  [#16624](https://github.com/rust-lang/cargo/pull/16624)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
