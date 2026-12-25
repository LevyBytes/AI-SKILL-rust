# Rust 1.5.0 (2015-12-10): Language and Miscellaneous

## Language

* When evaluating expressions at compile-time that are not
  compile-time constants (const-evaluating expressions in non-const
  contexts), incorrect code such as overlong bitshifts and arithmetic
  overflow will [generate a warning instead of an error](https://github.com/rust-lang/rfcs/blob/master/text/1229-compile-time-asserts.md),
  delaying the error until runtime. This will allow the
  const-evaluator to be expanded in the future backwards-compatibly.
* The `improper_ctypes` lint [no longer warns about using `isize` and
  `usize` in FFI](https://github.com/rust-lang/rust/pull/28779).

## Miscellaneous

* [Crate metadata size was reduced by 20%](https://github.com/rust-lang/rust/pull/28521).
* [Improvements to code generation reduced the size of libcore by 3.3
  MB and rustc's memory usage by 18MB](https://github.com/rust-lang/rust/pull/28778).
* [Improvements to deref translation increased performance in
  unoptimized builds](https://github.com/rust-lang/rust/pull/28491).
* Various errors in trait resolution [are deduplicated to only be
  reported once](https://github.com/rust-lang/rust/pull/28645).
* Rust has preliminary [support for rumprun kernels](https://github.com/rust-lang/rust/pull/28593).
* Rust has preliminary [support for NetBSD on amd64](https://github.com/rust-lang/rust/pull/28543).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
