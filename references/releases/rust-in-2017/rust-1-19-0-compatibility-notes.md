# Rust 1.19.0 (2017-07-20): Compatibility Notes

- [`MutexGuard<T>` may only be `Sync` if `T` is `Sync`.](https://github.com/rust-lang/rust/pull/41624)
- [`-Z` flags are now no longer allowed to be used on the stable
  compiler.](https://github.com/rust-lang/rust/pull/41751) This has been a warning for a year previous to this.
- [As a result of the `-Z` flag change, the `cargo-check` plugin no
  longer works](https://github.com/rust-lang/rust/issues/42844). Users should migrate to the built-in `check`
  command, which has been available since 1.16.
- [Ending a float literal with `._` is now a hard error.
  Example: `42._` .](https://github.com/rust-lang/rust/pull/41946)
- [Any use of a private `extern crate` outside of its module is now a
  hard error.](https://github.com/rust-lang/rust/issues/36886) This was previously a warning.
- [`use ::self::foo;` is now a hard error.](https://github.com/rust-lang/rust/issues/36888) `self` paths are always
  relative while the `::` prefix makes a path absolute, but was ignored and the
  path was relative regardless.
- [Floating point constants in match patterns is now a hard error](https://github.com/rust-lang/rust/issues/36890)
  This was previously a warning.
- [Struct or enum constants that don't derive `PartialEq` & `Eq` used
  match patterns is now a hard error](https://github.com/rust-lang/rust/issues/36891) This was previously a warning.
- [Lifetimes named `'_` are no longer allowed.](https://github.com/rust-lang/rust/issues/36892) This was previously
  a warning.
- [From the pound escape, lines consisting of multiple `#`s are
  now visible](https://github.com/rust-lang/rust/pull/41785)
- [It is an error to re-export private enum variants](https://github.com/rust-lang/rust/issues/42460). This is
  known to break a number of crates that depend on an older version of
  mustache.
- [On Windows, if `VCINSTALLDIR` is set incorrectly, `rustc` will try
  to use it to find the linker, and the build will fail where it did
  not previously](https://github.com/rust-lang/rust/issues/42607)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
