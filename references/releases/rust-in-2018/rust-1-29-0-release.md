# Rust 1.29.0 (2018-09-13)

## Compiler

- [Bumped minimum LLVM version to 5.0.](https://github.com/rust-lang/rust/pull/51899/)
- [Added `powerpc64le-unknown-linux-musl` target.](https://github.com/rust-lang/rust/pull/51619/)
- [Added `aarch64-unknown-hermit` and `x86_64-unknown-hermit` targets.](https://github.com/rust-lang/rust/pull/52861/)
- [Upgraded to LLVM 7.](https://github.com/rust-lang/rust/pull/51966/)

## Libraries

- [`Once::call_once` no longer requires `Once` to be `'static`.](https://github.com/rust-lang/rust/pull/52239/)
- [`BuildHasherDefault` now implements `PartialEq` and `Eq`.](https://github.com/rust-lang/rust/pull/52402/)
- [`Box<CStr>`, `Box<OsStr>`, and `Box<Path>` now implement `Clone`.](https://github.com/rust-lang/rust/pull/51912/)
- [Implemented `PartialEq<&str>` for `OsString` and `PartialEq<OsString>`
  for `&str`.](https://github.com/rust-lang/rust/pull/51178/)
- [`Cell<T>` now allows `T` to be unsized.](https://github.com/rust-lang/rust/pull/50494/)
- [`SocketAddr` is now stable on Redox.](https://github.com/rust-lang/rust/pull/52656/)

## Stabilized APIs

- [`Arc::downcast`](../../alloc/sync/arc-struct/conversions/downcast-and-downcast-unchecked.md#downcast)
- [`Iterator::flatten`](../../core/iter/iterator-trait/adapting/flatten.md)
- [`Rc::downcast`](../../alloc/rc/rc-struct/conversions/downcast-and-downcast-unchecked.md#downcast)

## Cargo

- [Cargo can silently fix some bad lockfiles.](https://github.com/rust-lang/cargo/pull/5831/) You can use
  `--locked` to disable this behavior.
- [`cargo-install` will now allow you to cross compile an install
  using `--target`.](https://github.com/rust-lang/cargo/pull/5614/)
- [Added the `cargo-fix` subcommand to automatically move project code from
  2015 edition to 2018.](https://github.com/rust-lang/cargo/pull/5723/)
- [`cargo doc` can now optionally document private types using the
  `--document-private-items` flag.](https://github.com/rust-lang/cargo/pull/5543)

## Misc

- [`rustdoc` now has the `--cap-lints` option which demotes all lints above
  the specified level to that level.](https://github.com/rust-lang/rust/pull/52354/) For example `--cap-lints warn`
  will demote `deny` and `forbid` lints to `warn`.
- [`rustc` and `rustdoc` will now have the exit code of `1` if compilation
  fails and `101` if there is a panic.](https://github.com/rust-lang/rust/pull/52197/)
- [A preview of clippy has been made available through rustup.](https://github.com/rust-lang/rust/pull/51122)
  You can install the preview with `rustup component add clippy-preview`.

## Compatibility Notes

- [`str::{slice_unchecked, slice_unchecked_mut}` are now deprecated.](https://github.com/rust-lang/rust/pull/51807/)
  Use `str::get_unchecked(begin..end)` instead.
- [`std::env::home_dir` is now deprecated for its unintuitive behavior.](https://github.com/rust-lang/rust/pull/51656/)
  Consider using the `home_dir` function from
  https://crates.io/crates/dirs instead.
- [`rustc` will no longer silently ignore invalid data in target spec.](https://github.com/rust-lang/rust/pull/52330/)
- [`cfg` attributes and `--cfg` command line flags are now more
  strictly validated.](https://github.com/rust-lang/rust/pull/53893/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
