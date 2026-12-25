# Cargo 1.85 (2025-02-20): docs and internal changes

## Documentation

- Clarify how `cargo::metadata` env var is selected.
  [#14842](https://github.com/rust-lang/cargo/pull/14842)
- cargo-info: Remove references to the default registry in `cargo-info` docs
  [#14880](https://github.com/rust-lang/cargo/pull/14880)
- contrib: add missing argument to Rustup Cargo workaround
  [#14954](https://github.com/rust-lang/cargo/pull/14954)
- SemVer: Add section on RPIT capturing
  [#14849](https://github.com/rust-lang/cargo/pull/14849)

## Internal

- Add the `test` cfg as a well known cfg before of compiler change.
  [#14963](https://github.com/rust-lang/cargo/pull/14963)
- Enable triagebot merge conflict notifications
  [#14972](https://github.com/rust-lang/cargo/pull/14972)
- Limit release trigger to `0.*` tags
  [#14940](https://github.com/rust-lang/cargo/pull/14940)
- Simplify `SourceID` Hash.
  [#14800](https://github.com/rust-lang/cargo/pull/14800)
- build-rs: Automatically emits `rerun-if-env-changed`
  when accessing environment variables Cargo sets for build script executions.
  [#14911](https://github.com/rust-lang/cargo/pull/14911)
- build-rs: Correctly refer to the item in assert
  [#14913](https://github.com/rust-lang/cargo/pull/14913)
- build-rs: Add the 'error' directive
  [#14910](https://github.com/rust-lang/cargo/pull/14910)
- build-rs: Remove meaningless 'cargo_cfg_debug_assertions'
  [#14901](https://github.com/rust-lang/cargo/pull/14901)
- cargo-package: split `cargo_package` to modules
  [#14959](https://github.com/rust-lang/cargo/pull/14959)
  [#14982](https://github.com/rust-lang/cargo/pull/14982)
- cargo-test-support: `requires` attribute accepts string literals for cmds
  [#14875](https://github.com/rust-lang/cargo/pull/14875)
- cargo-test-support: Switch from 'exec_with_output' to 'run'
  [#14848](https://github.com/rust-lang/cargo/pull/14848)
- cargo-test-support: track caller for `.crate` file publish verification
  [#14992](https://github.com/rust-lang/cargo/pull/14992)
- test: Verify `-Cmetadata` directly, not through `-Cextra-filename`
  [#14846](https://github.com/rust-lang/cargo/pull/14846)
- test: ensure PGO works
  [#14859](https://github.com/rust-lang/cargo/pull/14859)
  [#14874](https://github.com/rust-lang/cargo/pull/14874)
  [#14887](https://github.com/rust-lang/cargo/pull/14887)
- Update dependencies.
  [#14867](https://github.com/rust-lang/cargo/pull/14867)
  [#14871](https://github.com/rust-lang/cargo/pull/14871)
  [#14878](https://github.com/rust-lang/cargo/pull/14878)
  [#14879](https://github.com/rust-lang/cargo/pull/14879)
  [#14975](https://github.com/rust-lang/cargo/pull/14975)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
