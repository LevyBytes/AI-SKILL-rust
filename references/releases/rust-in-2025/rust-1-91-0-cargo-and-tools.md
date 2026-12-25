# Rust 1.91.0 (2025-10-30): Cargo and Rustdoc

## Cargo

- 🎉 Stabilize `build.build-dir`.
  This config sets the directory where intermediate build artifacts are stored.
  These artifacts are produced by Cargo and rustc during the build process.
  End users usually won't need to interact with them, and the layout inside
  `build-dir` is an implementation detail that may change without notice.
  ([config doc](../../cargo/cargo-reference/configuration/compiler-settings/build-target-dir-and-build-dir.md#buildbuild-dir))
  ([build cache doc](../../cargo/cargo-reference/build-cache.md))
  [#15833](https://github.com/rust-lang/cargo/pull/15833)
  [#15840](https://github.com/rust-lang/cargo/pull/15840)
- The `--target` flag and the `build.target` configuration can now take literal
  `"host-tuple"` string, which will internally be substituted by the host
  machine's target triple.
  [#15838](https://github.com/rust-lang/cargo/pull/15838)
  [#16003](https://github.com/rust-lang/cargo/pull/16003)
  [#16032](https://github.com/rust-lang/cargo/pull/16032)

## Rustdoc

- [In search results, rank doc aliases lower than non-alias items with the same name](https://github.com/rust-lang/rust/pull/145100)
- [Raw pointers now work in type-based search like references](https://github.com/rust-lang/rust/pull/145731). This means you can now search for things like `*const u8 ->`, and additionally functions that take or return raw pointers will now display their signature properly in search results.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
