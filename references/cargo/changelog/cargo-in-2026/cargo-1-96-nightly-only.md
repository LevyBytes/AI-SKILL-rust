# Cargo 1.96 (2026-05-28): Nightly only

- `unstable-editions`: Show the required Rust version in the error
  when a package declares an unstable edition.
  [#16653](https://github.com/rust-lang/cargo/pull/16653)
- `native-completions`: complete `--config` argument
  [#16249](https://github.com/rust-lang/cargo/pull/16249)
- `-Zbuild-dir-new-layout`: Simplified build script bin names in new layout
  [#16812](https://github.com/rust-lang/cargo/pull/16812)
  [#16855](https://github.com/rust-lang/cargo/pull/16855)
- `-Zbuild-std`: ignore implicit std dependencies in `unused-crate-dependencies` lint
  [#16677](https://github.com/rust-lang/cargo/pull/16677)
- `-Zcargo-lints`: Add `unused_dependencies` lint
  [#16600](https://github.com/rust-lang/cargo/pull/16600)
- `-Zlockfile-path`: cargo-install ignores `resolver.lockfile-path`
  [#16823](https://github.com/rust-lang/cargo/pull/16823)
- `-Zscript`: Inject an edition into scripts for `cargo fix`.
  [#16678](https://github.com/rust-lang/cargo/pull/16678)
- `-Zscript`: suppress `unused_features` lint for embedded
  [#16714](https://github.com/rust-lang/cargo/pull/16714)
- `-Zscript`: Force script edition warnings on quiet
  [#16848](https://github.com/rust-lang/cargo/pull/16848)
- `-Zjson-target-spec`: mention this is a cargo Z flag in error message
  [#16793](https://github.com/rust-lang/cargo/pull/16793)
- `-Zwarnings`: `build.warnings=allow` should not hide denied diagnostics and hard warnings
  [#16824](https://github.com/rust-lang/cargo/pull/16824)
  [#16827](https://github.com/rust-lang/cargo/pull/16827)
- `-Zwarnings`: Make build.warnings ignore non-local deps
  [#16760](https://github.com/rust-lang/cargo/pull/16760)
- `-Zwarnings`: Stop on denying warnings without `--keep-going`
  [#16725](https://github.com/rust-lang/cargo/pull/16725)
- `-Zwarnings`: Turn warning summaries into errors also
  [#16721](https://github.com/rust-lang/cargo/pull/16721)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
