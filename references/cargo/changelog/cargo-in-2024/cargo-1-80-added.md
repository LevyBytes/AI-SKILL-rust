# Cargo 1.80 (2024-07-25): new features

[b60a1555...rust-1.80.0](https://github.com/rust-lang/cargo/compare/b60a1555...rust-1.80.0)

## Added

- 🎉 Stabilize `-Zcheck-cfg`! This by default enables rustc's checking of
  conditional compilation at compile time, which verifies that the crate is
  correctly handling conditional compilation for different target platforms or
  features. Internally, cargo will be passing a new command line option
  `--check-cfg` to all rustc and rustdoc invocations.

  A new build script invocation
  [`cargo::rustc-check-cfg=CHECK_CFG`](../../cargo-reference/build-scripts/output-instructions/rustc-cfg-and-rustc-check-cfg.md)
  is added along with this stabilization, as a way to add custom cfgs to the
  list of expected cfg names and values.

  If a build script is not an option for your package, Cargo provides a config
  [`[lints.rust.unexpected_cfgs.check-cfg]`](../../../compiler/checking-conditional-configurations/cargo-specifics.md#check-cfg-in-lintsrust-table)
  to add known custom cfgs statically.

  ([RFC 3013](https://github.com/rust-lang/rfcs/blob/master/text/3013-conditional-compilation-checking.md))
  ([docs](../../../compiler/checking-conditional-configurations/cargo-specifics.md))
  [#13571](https://github.com/rust-lang/cargo/pull/13571)
  [#13865](https://github.com/rust-lang/cargo/pull/13865)
  [#13869](https://github.com/rust-lang/cargo/pull/13869)
  [#13884](https://github.com/rust-lang/cargo/pull/13884)
  [#13913](https://github.com/rust-lang/cargo/pull/13913)
  [#13937](https://github.com/rust-lang/cargo/pull/13937)
  [#13958](https://github.com/rust-lang/cargo/pull/13958)

- 🎉 cargo-update: Allows `--precise` to specify a yanked version of a package,
  and will update the lockfile accordingly.
  [#13974](https://github.com/rust-lang/cargo/pull/13974)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-180-2024-07-25).
