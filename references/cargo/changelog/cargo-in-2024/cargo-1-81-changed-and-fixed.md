# Cargo 1.81 (2024-09-05): changes and fixes

[34a6a87d...rust-1.81.0](https://github.com/rust-lang/cargo/compare/34a6a87d...rust-1.81.0)

## Changed

- ❗️ cargo-package: Disallow `package.license-file` and `package.readme` pointing
  to non-existent files during packaging.
  [#13921](https://github.com/rust-lang/cargo/pull/13921)
- ❗️ cargo-package: generated `.cargo_vcs_info.json` is always included,
  even when `--allow-dirty` is passed.
  [#13960](https://github.com/rust-lang/cargo/pull/13960)
- ❗️ Disallow passing `--release`/`--debug` flag along with the `--profile` flag.
  [#13971](https://github.com/rust-lang/cargo/pull/13971)
- ❗️ Remove `lib.plugin` key support in Cargo.toml.
  Rust plugin support has been deprecated for four years and was removed in 1.75.0.
  [#13902](https://github.com/rust-lang/cargo/pull/13902)
  [#14038](https://github.com/rust-lang/cargo/pull/14038)
- Make the calculation of `-Cmetadata` for rustc consistent across platforms.
  [#14107](https://github.com/rust-lang/cargo/pull/14107)
- Emit a warning when `edition` is unset, even when MSRV is unset.
  [#14110](https://github.com/rust-lang/cargo/pull/14110)

## Fixed

- Fix a proc-macro example from a dependency affecting feature resolution.
  [#13892](https://github.com/rust-lang/cargo/pull/13892)
- Don't warn on duplicate packages from using '..'.
  [#14234](https://github.com/rust-lang/cargo/pull/14234)
- Don't `du` on every git source load.
  [#14252](https://github.com/rust-lang/cargo/pull/14252)
- Don't warn about unreferenced duplicate packages
  [#14239](https://github.com/rust-lang/cargo/pull/14239)
- cargo-publish: Don't strip non-dev features for renamed dependencies from the
  HTTP JSON body sent to the registry.
  The bug only affected third-party registries.
  [#14328](https://github.com/rust-lang/cargo/pull/14328)
- cargo-vendor: don't copy source files of excluded Cargo targets when vendoring.
  [#14368](https://github.com/rust-lang/cargo/pull/14368)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-181-2024-09-05).
