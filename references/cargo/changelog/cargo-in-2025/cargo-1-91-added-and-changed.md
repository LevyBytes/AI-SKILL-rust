# Cargo 1.91 (2025-10-30): new features and changes

[840b83a1...rust-1.91.0](https://github.com/rust-lang/cargo/compare/840b83a1...rust-1.91.0)

## Added

- 🎉 Stabilize `build.build-dir`.
  This config sets the directory where intermediate build artifacts are stored.
  These artifacts are produced by Cargo and rustc during the build process.
  End users usually won't need to interact with them, and the layout inside
  `build-dir` is an implementation detail that may change without notice.
  ([config doc](../../cargo-reference/configuration/compiler-settings/build-target-dir-and-build-dir.md#buildbuild-dir))
  ([build cache doc](../../cargo-reference/build-cache.md))
  [#15833](https://github.com/rust-lang/cargo/pull/15833)
  [#15840](https://github.com/rust-lang/cargo/pull/15840)
- The `--target` flag and the `build.target` configuration can now take literal
  `"host-tuple"` string, which will internally be substituted by the host
  machine's target triple.
  [#15838](https://github.com/rust-lang/cargo/pull/15838)
  [#16003](https://github.com/rust-lang/cargo/pull/16003)
  [#16032](https://github.com/rust-lang/cargo/pull/16032)

## Changed

- ❗️ `cargo publish` no longer keeps `.crate` tarballs as final build artifacts
  when `build.build-dir` is set. These tarballs were previously included due to
  an oversight and are now treated as intermediate artifacts.
  To get `.crate` tarballs as final artifacts, use `cargo package`.
  In a future version, this change will apply regardless of `build.build-dir`.
  [#15910](https://github.com/rust-lang/cargo/pull/15910)
- Adjust Cargo messages to match rustc diagnostic style
  [#15928](https://github.com/rust-lang/cargo/pull/15928)
- More helpful error for invalid `cargo-features = []`
  [#15781](https://github.com/rust-lang/cargo/pull/15781)
- Don't stop at first error when emitting lints and warnings
  [#15889](https://github.com/rust-lang/cargo/pull/15889)
- Show the bad manifest path in the error message
  [#15896](https://github.com/rust-lang/cargo/pull/15896)
- Suggest workspace hints for invalid boolean dependencies
  [#15507](https://github.com/rust-lang/cargo/pull/15507)
- cargo-package: Always reuse the workspace's target-dir during the package
  verification. Previously Cargo created a new standalone target directory
  within the unpacked source.
  [#15783](https://github.com/rust-lang/cargo/pull/15783)
- cargo-publish: Add more context to publish-failed error message
  [#15879](https://github.com/rust-lang/cargo/pull/15879)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-191-2025-10-30).
