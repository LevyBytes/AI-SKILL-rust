# Cargo 1.88 (2025-06-26): new features, changes and fixes

[a6c604d1...rust-1.88.0](https://github.com/rust-lang/cargo/compare/a6c604d1...rust-1.88.0)

## Added

- 🎉 Stabilize automatic garbage collection for global caches.

  When building, Cargo downloads and caches crates needed as dependencies.
  Historically, these downloaded files would never be cleaned up, leading to an
  unbounded amount of disk usage in Cargo's home directory. In this version,
  Cargo introduces a garbage collection mechanism to automatically clean up old
  files (e.g. .crate files). Cargo will remove files downloaded from the network
  if not accessed in 3 months, and files obtained from the local system if not
  accessed in 1 month. Note that this automatic garbage collection will not take
  place if running offline (using `--offline` or `--frozen`).

  Cargo 1.78 and newer track the access information needed for this garbage
  collection. If you regularly use versions of Cargo older than 1.78, in
  addition to running current versions of Cargo, and you expect to have some
  crates accessed exclusively by the older versions of Cargo and don't want to
  re-download those crates every ~3 months, you may wish to set
  `cache.auto-clean-frequency = "never"` in the Cargo configuration.
  ([docs](../../cargo-reference/configuration/cache-auto-clean.md))
  [#14287](https://github.com/rust-lang/cargo/pull/14287)
- Allow boolean literals as cfg predicates in Cargo.toml and configurations.
  For example, `[target.'cfg(not(false))'.dependencies]` is a valid cfg predicate.
  ([RFC 3695](https://github.com/rust-lang/rfcs/pull/3695))
  [#14649](https://github.com/rust-lang/cargo/pull/14649)

## Changed

- Don't canonicalize executable path for the `CARGO` environment variable.
  [#15355](https://github.com/rust-lang/cargo/pull/15355)
- Print target and package names formatted as file hyperlinks.
  [#15405](https://github.com/rust-lang/cargo/pull/15405)
- Make sure library search paths inside `OUT_DIR` precede external paths.
  [#15221](https://github.com/rust-lang/cargo/pull/15221)
- Suggest similar looking feature names when feature is missing.
  [#15454](https://github.com/rust-lang/cargo/pull/15454)
- Use `zlib-rs` for gzip (de)compression for `.crate` tarballs.
  [#15417](https://github.com/rust-lang/cargo/pull/15417)

## Fixed

- build-rs: Correct name of `CARGO_CFG_FEATURE`
  [#15420](https://github.com/rust-lang/cargo/pull/15420)
- cargo-tree: Make output more deterministic
  [#15369](https://github.com/rust-lang/cargo/pull/15369)
- cargo-package: dont fail the entire command when the dirtiness check failed,
  as git status check is mostly informational.
  [#15416](https://github.com/rust-lang/cargo/pull/15416)
  [#15419](https://github.com/rust-lang/cargo/pull/15419)
- Fixed `cargo rustc --bin` panicking on unknown bin names
  [#15515](https://github.com/rust-lang/cargo/pull/15515)
  [#15497](https://github.com/rust-lang/cargo/pull/15497)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-188-2025-06-26).
