# Rust 1.15.0 (2017-02-02): Compatibility Notes

* [A number of minor changes to name resolution have been activated](https://github.com/rust-lang/rust/pull/37127).
  They add up to more consistent semantics, allowing for future evolution of
  Rust macros. Specified in [RFC 1560](https://github.com/rust-lang/rfcs/blob/master/text/1560-name-resolution.md), see its section on ["changes"](https://github.com/rust-lang/rfcs/blob/master/text/1560-name-resolution.md#changes-to-name-resolution-rules) for
  details of what is different. The breaking changes here have been transitioned
  through the [`legacy_imports`](https://github.com/rust-lang/rust/pull/38271) lint since 1.14, with no known regressions.
* [In this release, Cargo build scripts no longer have access to the `OUT_DIR`
  environment variable at build time via `env!("OUT_DIR")`](https://github.com/rust-lang/cargo/issues/3368). They
  should instead check the variable at runtime with `std::env`. That the value
  was set at build time was a bug, and incorrect when cross-compiling. This
  change is known to cause breakage.
* [Higher-ranked lifetimes are no longer allowed to appear _only_ in associated
  types](https://github.com/rust-lang/rust/issues/33685). The [`hr_lifetime_in_assoc_type` lint](https://github.com/rust-lang/rust/issues/33685) has been a warning since
  1.10 and is now an error by default. It will become a hard error in the near
  future.
* [The semantics relating modules to file system directories are changing in
  minor ways](https://github.com/rust-lang/rust/pull/37602). This is captured in the new `legacy_directory_ownership`
  lint, which is a warning in this release, and will become a hard error in the
  future.
* [Rust-ABI symbols are no longer exported from cdylibs](https://github.com/rust-lang/rust/pull/38117)
* [Once `Peekable` peeks a `None` it will return that `None` without re-querying
  the underlying iterator](https://github.com/rust-lang/rust/pull/37834)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
