# Cargo 1.79 (2024-06-13): Nightly only

- 🔥 cargo-update: allows `--precise` to specify a pre-release version of a package
  ([RFC 3493](https://github.com/rust-lang/rfcs/blob/master/text/3493-precise-pre-release-cargo-update.md))
  ([docs](../../cargo-reference/unstable-features/enabling-unstable-features.md))
  [#13626](https://github.com/rust-lang/cargo/pull/13626)
- RFC 3491: Unused dependencies cleanup
  [#13778](https://github.com/rust-lang/cargo/pull/13778)
- `-Zcargo-lints`: Add a basic linting system for Cargo.
  This is still under development and not available for general use.
  [#13621](https://github.com/rust-lang/cargo/pull/13621)
  [#13635](https://github.com/rust-lang/cargo/pull/13635)
  [#13797](https://github.com/rust-lang/cargo/pull/13797)
  [#13740](https://github.com/rust-lang/cargo/pull/13740)
  [#13801](https://github.com/rust-lang/cargo/pull/13801)
  [#13852](https://github.com/rust-lang/cargo/pull/13852)
  [#13853](https://github.com/rust-lang/cargo/pull/13853)
- 🔥 `edition2024`: Add default Edition2024 to resolver v3 (MSRV-aware resolver).
  [#13785](https://github.com/rust-lang/cargo/pull/13785)
- `edition2024`: Remove underscore field support in 2024.
  [#13783](https://github.com/rust-lang/cargo/pull/13783)
  [#13798](https://github.com/rust-lang/cargo/pull/13798)
  [#13800](https://github.com/rust-lang/cargo/pull/13800)
  [#13804](https://github.com/rust-lang/cargo/pull/13804)
- `edition2024`: Error on `[project]` in Edition 2024
  [#13747](https://github.com/rust-lang/cargo/pull/13747)
- `-Zmsrv-policy`: Respect '--ignore-rust-version'
  [#13738](https://github.com/rust-lang/cargo/pull/13738)
- `-Zmsrv-policy`: Add `--ignore-rust-version` to update/generate-lockfile
  [#13741](https://github.com/rust-lang/cargo/pull/13741)
  [#13742](https://github.com/rust-lang/cargo/pull/13742)
- `-Zmsrv-policy`: Put MSRV-aware resolver behind a config
  [#13769](https://github.com/rust-lang/cargo/pull/13769)
- `-Zmsrv-policy`: Error, rather than panic, on rust-version 'x'
  [#13771](https://github.com/rust-lang/cargo/pull/13771)
- `-Zmsrv-policy`: Fallback to 'rustc -V' for MSRV resolving.
  [#13743](https://github.com/rust-lang/cargo/pull/13743)
- `-Zmsrv-policy`: Add v3 resolver for MSRV-aware resolving
  [#13776](https://github.com/rust-lang/cargo/pull/13776)
- `-Zmsrv-policy`: Don't respect MSRV for non-local installs
  [#13790](https://github.com/rust-lang/cargo/pull/13790)
- `-Zmsrv-policy`: Track when MSRV is explicitly set, either way
  [#13732](https://github.com/rust-lang/cargo/pull/13732)
- test: don't compress test registry crates.
  [#13744](https://github.com/rust-lang/cargo/pull/13744)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
