# Cargo 1.82 (2024-10-17): docs and internal changes

## Documentation

- Convert comments to doc comments for `Workspace`.
  [#14397](https://github.com/rust-lang/cargo/pull/14397)
- Fix MSRV indicator for `workspace.package` and `workspace.dependencies`.
  [#14400](https://github.com/rust-lang/cargo/pull/14400)
- FAQ: remove outdated Cargo offline usage section.
  [#14336](https://github.com/rust-lang/cargo/pull/14336)

## Internal

- Enhanced `cargo-test-support` usability and documentation.
  [#14266](https://github.com/rust-lang/cargo/pull/14266)
  [#14268](https://github.com/rust-lang/cargo/pull/14268)
  [#14269](https://github.com/rust-lang/cargo/pull/14269)
  [#14270](https://github.com/rust-lang/cargo/pull/14270)
  [#14272](https://github.com/rust-lang/cargo/pull/14272)
- Made summary sync by using Arc instead of Rc
  [#14260](https://github.com/rust-lang/cargo/pull/14260)
- Used `Rc` instead of `Arc` for storing rustflags
  [#14273](https://github.com/rust-lang/cargo/pull/14273)
- Removed rustc probe for `--check-cfg` support
  [#14302](https://github.com/rust-lang/cargo/pull/14302)
- Renamed 'resolved' to 'normalized' for all manifest normalization related items.
  [#14342](https://github.com/rust-lang/cargo/pull/14342)
- cargo-util-schemas: Added `TomlPackage::new`, `Default` for `TomlWorkspace`
  [#14271](https://github.com/rust-lang/cargo/pull/14271)
- ci: Switch macos aarch64 to nightly
  [#14382](https://github.com/rust-lang/cargo/pull/14382)
- mdman: Normalize newlines when rendering options
  [#14428](https://github.com/rust-lang/cargo/pull/14428)
- perf: dont call wrap in a no-op `source_id::with*`
  [#14318](https://github.com/rust-lang/cargo/pull/14318)
- test: Migrated more tests to snapbox
  [#14242](https://github.com/rust-lang/cargo/pull/14242)
  [#14244](https://github.com/rust-lang/cargo/pull/14244)
  [#14293](https://github.com/rust-lang/cargo/pull/14293)
  [#14297](https://github.com/rust-lang/cargo/pull/14297)
  [#14319](https://github.com/rust-lang/cargo/pull/14319)
  [#14402](https://github.com/rust-lang/cargo/pull/14402)
  [#14410](https://github.com/rust-lang/cargo/pull/14410)
- test: don't rely on absence of `RUST_BACKTRACE`
  [#14441](https://github.com/rust-lang/cargo/pull/14441)
- test: Use gmake on AIX
  [#14323](https://github.com/rust-lang/cargo/pull/14323)
- Updated to `gix` 0.64.0
  [#14332](https://github.com/rust-lang/cargo/pull/14332)
- Updated to `rusqlite` 0.32.0
  [#14334](https://github.com/rust-lang/cargo/pull/14334)
- Updated to `windows-sys` 0.59
  [#14335](https://github.com/rust-lang/cargo/pull/14335)
- Update dependencies.
  [#14299](https://github.com/rust-lang/cargo/pull/14299)
  [#14303](https://github.com/rust-lang/cargo/pull/14303)
  [#14324](https://github.com/rust-lang/cargo/pull/14324)
  [#14329](https://github.com/rust-lang/cargo/pull/14329)
  [#14331](https://github.com/rust-lang/cargo/pull/14331)
  [#14391](https://github.com/rust-lang/cargo/pull/14391)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
