# Cargo 1.97 (2026-07-09): docs and internal changes

## Documentation

- Clarified "api" in registry's `config.json` should not include a trailing slash.
  [#16869](https://github.com/rust-lang/cargo/pull/16869)
- Clarified `.cargo-checksum.json` is not a security mechanism
  [#16966](https://github.com/rust-lang/cargo/pull/16966)
- Clarified that if `include` is specified,
  gitignore rules of the repo and global git config are not applied.
  [#16890](https://github.com/rust-lang/cargo/pull/16890)
- Switch from third-party to first-party unused deps detection
  [#16946](https://github.com/rust-lang/cargo/pull/16946)
- cargo-update: clarified `--precise <yanked>` is on stable
  [#16944](https://github.com/rust-lang/cargo/pull/16944)
- cargo-package: Better highlight `--list` for include/exclude
  [#16891](https://github.com/rust-lang/cargo/pull/16891)

## Internal

- Convert more network operations to async,
  including GitHub fast path and `.crate` downloads.
  [#16899](https://github.com/rust-lang/cargo/pull/16899)
  [#16900](https://github.com/rust-lang/cargo/pull/16900)
  [#16898](https://github.com/rust-lang/cargo/pull/16898)
  [#16902](https://github.com/rust-lang/cargo/pull/16902)
  [#16903](https://github.com/rust-lang/cargo/pull/16903)
  [#16909](https://github.com/rust-lang/cargo/pull/16909)
  [#16912](https://github.com/rust-lang/cargo/pull/16912)
- Remove `curl` dependency from `crates-io` crate
  [#16936](https://github.com/rust-lang/cargo/pull/16936)
- Remove `windows-sys` dependency from `home`
  [#16918](https://github.com/rust-lang/cargo/pull/16918)
- Use `portable-atomic` for 64-bit atomics
  [#16906](https://github.com/rust-lang/cargo/pull/16906)
- build-rs: Ensure we lint the crate
  [#16930](https://github.com/rust-lang/cargo/pull/16930)
- ci: Pin GitHub Actions to commit SHAs
  [#16867](https://github.com/rust-lang/cargo/pull/16867)
  [#16868](https://github.com/rust-lang/cargo/pull/16868)
- ci: update to macos-15
  [#16996](https://github.com/rust-lang/cargo/pull/16996)
- ci: Use `actions/deploy-pages` for Cargo Contributor Guide deployment
  [#16876](https://github.com/rust-lang/cargo/pull/16876)
- test: Add test for cargo install with github fastpath
  [#16866](https://github.com/rust-lang/cargo/pull/16866)
- test: Fix flaky tests
  [#16914](https://github.com/rust-lang/cargo/pull/16914)
  [#16915](https://github.com/rust-lang/cargo/pull/16915)
  [#16916](https://github.com/rust-lang/cargo/pull/16916)
  [#16922](https://github.com/rust-lang/cargo/pull/16922)
- test: cover search API redirects
  [#16971](https://github.com/rust-lang/cargo/pull/16971)
- test: add regression test for full-hash GitHub fast path
  [#16919](https://github.com/rust-lang/cargo/pull/16919)
- Update dependencies.
  [#16883](https://github.com/rust-lang/cargo/pull/16883)
  [#16897](https://github.com/rust-lang/cargo/pull/16897)
  [#16931](https://github.com/rust-lang/cargo/pull/16931)
  [#16932](https://github.com/rust-lang/cargo/pull/16932)
  [#16938](https://github.com/rust-lang/cargo/pull/16938)
  [#16941](https://github.com/rust-lang/cargo/pull/16941)
  [#16945](https://github.com/rust-lang/cargo/pull/16945)
  [#16952](https://github.com/rust-lang/cargo/pull/16952)
  [#16953](https://github.com/rust-lang/cargo/pull/16953)
  [#16979](https://github.com/rust-lang/cargo/pull/16979)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
