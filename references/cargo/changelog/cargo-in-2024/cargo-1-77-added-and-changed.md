# Cargo 1.77 (2024-03-21): new features and changes

[1a2666dd...rust-1.77.0](https://github.com/rust-lang/cargo/compare/1a2666dd...rust-1.77.0)

## Added

- 🎉 Stabilize the package identifier format as [Package ID Spec](../../cargo-reference/package-id-specifications.md).
  This format can be used across most of the commands in Cargo, including the
  `--package`/`-p` flag, `cargo pkgid`, `cargo metadata`, and JSON messages
  from `--message-format=json`.
  [#12914](https://github.com/rust-lang/cargo/pull/12914)
  [#13202](https://github.com/rust-lang/cargo/pull/13202)
  [#13311](https://github.com/rust-lang/cargo/pull/13311)
  [#13298](https://github.com/rust-lang/cargo/pull/13298)
  [#13322](https://github.com/rust-lang/cargo/pull/13322)
- Add colors to `-Zhelp` console output
  [#13269](https://github.com/rust-lang/cargo/pull/13269)
- build script: Extend the build directive syntax with `cargo::`.
  [#12201](https://github.com/rust-lang/cargo/pull/12201)
  [#13212](https://github.com/rust-lang/cargo/pull/13212)

## Changed

- 🎉 Disabling debuginfo now implies `strip = "debuginfo"` (when `strip` is not set)
  to strip pre-existing debuginfo coming from the standard library,
  reducing the default size of release binaries considerably
  (from ~4.5 MiB down to ~450 KiB for helloworld on Linux x64).
  [#13257](https://github.com/rust-lang/cargo/pull/13257)
- Add `rustc` style errors for manifest parsing.
  [#13172](https://github.com/rust-lang/cargo/pull/13172)
- Deprecate rustc plugin support in cargo
  [#13248](https://github.com/rust-lang/cargo/pull/13248)
- cargo-vendor: Hold the mutate exclusive lock when vendoring.
  [#12509](https://github.com/rust-lang/cargo/pull/12509)
- crates-io: Set `Content-Type: application/json` only for requests with a body payload
  [#13264](https://github.com/rust-lang/cargo/pull/13264)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-177-2024-03-21).
