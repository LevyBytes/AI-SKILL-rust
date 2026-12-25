# Rust 1.4.0 (2015-10-29): Highlights, Language and Miscellaneous

## Rust 1.4.0

* ~1200 changes, numerous bugfixes

## Highlights

* Windows builds targeting the 64-bit MSVC ABI and linker (instead of
  GNU) are now supported and recommended for use.

## Language

* `use` statements that import multiple items [can now rename
  them](https://github.com/rust-lang/rust/pull/27451), as in `use foo::{bar as kitten, baz as puppy}`.
* [Binops work correctly on fat pointers](https://github.com/rust-lang/rust/pull/28270).
* `pub extern crate`, which does not behave as expected, [issues a
  warning](https://github.com/rust-lang/rust/pull/28486) until a better solution is found.

## Miscellaneous

* The compiler [no longer uses the 'morestack' feature to prevent
  stack overflow](https://github.com/rust-lang/rust/pull/27338). Instead it uses guard pages and stack
  probes (though stack probes are not yet implemented on any platform
  but Windows).
* [The compiler matches traits faster when projections are involved](https://github.com/rust-lang/rust/pull/27866).
* The 'improper_ctypes' lint [no longer warns about use of `isize` and
  `usize`](https://github.com/rust-lang/rust/pull/28779).
* [Cargo now displays useful information about what its doing during
  `cargo update`](https://github.com/rust-lang/cargo/pull/1931).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
