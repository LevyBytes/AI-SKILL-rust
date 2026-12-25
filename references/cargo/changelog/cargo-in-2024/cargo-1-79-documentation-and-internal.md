# Cargo 1.79 (2024-06-13): docs and internal changes

## Documentation

- Clarify `--locked` ensuring that Cargo uses dependency versions in lockfile
  [#13665](https://github.com/rust-lang/cargo/pull/13665)
- Clarify the precedence of  `RUSTC_WORKSPACE_WRAPPER` and `RUSTC_WRAPPER`.
  [#13648](https://github.com/rust-lang/cargo/pull/13648)
- Clarify only in the root Cargo.toml the `[workspace]` section is allowed.
  [#13753](https://github.com/rust-lang/cargo/pull/13753)
- Clarify the differences between virtual and real manifests.
  [#13794](https://github.com/rust-lang/cargo/pull/13794)

## Internal

- 🎉 New member crates [`cargo-test-support`](https://crates.io/crates/cargo-test-support)
  and [`cargo-test-macro`](https://crates.io/crates/cargo-test-macro)!
  They are designed for testing Cargo itself,
  so no guarantee on any stability across versions.
  The crates.io publish of this crate is the same as other members crates.
  They follow Rust's [6-week release process](https://doc.crates.io/contrib/process/release.html#cratesio-publishing).
  [#13418](https://github.com/rust-lang/cargo/pull/13418)
- Fix publish script due to crates.io CDN change
  [#13614](https://github.com/rust-lang/cargo/pull/13614)
- Push diagnostic complexity on annotate-snippets
  [#13619](https://github.com/rust-lang/cargo/pull/13619)
- cargo-package: Simplify getting of published Manifest
  [#13666](https://github.com/rust-lang/cargo/pull/13666)
- ci: update macos images to macos-13
  [#13685](https://github.com/rust-lang/cargo/pull/13685)
- manifest: Split out an explicit step to resolve `Cargo.toml`
  [#13693](https://github.com/rust-lang/cargo/pull/13693)
- manifest: Decouple target discovery from Target creation
  [#13701](https://github.com/rust-lang/cargo/pull/13701)
- manifest: Expose surce/spans for VirtualManifests
  [#13603](https://github.com/rust-lang/cargo/pull/13603)
- Update dependencies
  [#13609](https://github.com/rust-lang/cargo/pull/13609)
  [#13674](https://github.com/rust-lang/cargo/pull/13674)
  [#13675](https://github.com/rust-lang/cargo/pull/13675)
  [#13679](https://github.com/rust-lang/cargo/pull/13679)
  [#13680](https://github.com/rust-lang/cargo/pull/13680)
  [#13692](https://github.com/rust-lang/cargo/pull/13692)
  [#13731](https://github.com/rust-lang/cargo/pull/13731)
  [#13760](https://github.com/rust-lang/cargo/pull/13760)
  [#13950](https://github.com/rust-lang/cargo/pull/13950)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
