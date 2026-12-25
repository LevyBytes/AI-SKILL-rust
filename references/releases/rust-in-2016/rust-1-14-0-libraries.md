# Rust 1.14.0 (2016-12-22): Libraries

* [`println!()`, with no arguments, prints newline](https://github.com/rust-lang/rust/pull/36825).
  Previously, an empty string was required to achieve the same.
* [`Wrapping` impls standard binary and unary operators, as well as
   the `Sum` and `Product` iterators](https://github.com/rust-lang/rust/pull/37356)
* [Implement `From<Cow<str>> for String` and `From<Cow<[T]>> for Vec<T>`](https://github.com/rust-lang/rust/pull/37326)
* [Improve `fold` performance for `chain`, `cloned`, `map`, and
  `VecDeque` iterators](https://github.com/rust-lang/rust/pull/37315)
* [Improve `SipHasher` performance on small values](https://github.com/rust-lang/rust/pull/37312)
* [Add Iterator trait TrustedLen to enable better FromIterator /
  Extend](https://github.com/rust-lang/rust/pull/37306)
* [Expand `.zip()` specialization to `.map()` and `.cloned()`](https://github.com/rust-lang/rust/pull/37230)
* [`ReadDir` implements `Debug`](https://github.com/rust-lang/rust/pull/37221)
* [Implement `RefUnwindSafe` for atomic types](https://github.com/rust-lang/rust/pull/37178)
* [Specialize `Vec::extend` to `Vec::extend_from_slice`](https://github.com/rust-lang/rust/pull/37094)
* [Avoid allocations in `Decoder::read_str`](https://github.com/rust-lang/rust/pull/37064)
* [`io::Error` implements `From<io::ErrorKind>`](https://github.com/rust-lang/rust/pull/37037)
* [Impl `Debug` for raw pointers to unsized data](https://github.com/rust-lang/rust/pull/36880)
* [Don't reuse `HashMap` random seeds](https://github.com/rust-lang/rust/pull/37470)
* [The internal memory layout of `HashMap` is more cache-friendly, for
  significant improvements in some operations](https://github.com/rust-lang/rust/pull/36692)
* [`HashMap` uses less memory on 32-bit architectures](https://github.com/rust-lang/rust/pull/36595)
* [Impl `Add<{str, Cow<str>}>` for `Cow<str>`](https://github.com/rust-lang/rust/pull/36430)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
