# Rust 1.5.0 (2015-12-10): Libraries

* `Arc<T>` and `Rc<T>` are [covariant with respect to `T` instead of
  invariant](https://github.com/rust-lang/rust/pull/29110).
* `Default` is [implemented for mutable slices](https://github.com/rust-lang/rust/pull/29245).
* `FromStr` is [implemented for `SockAddrV4` and `SockAddrV6`](https://github.com/rust-lang/rust/pull/29190).
* There are now `From` conversions [between floating point
  types](https://github.com/rust-lang/rust/pull/29129) where the conversions are lossless.
* There are now `From` conversions [between integer types](https://github.com/rust-lang/rust/pull/28921) where
  the conversions are lossless.
* [`fs::Metadata` implements `Clone`](https://github.com/rust-lang/rust/pull/29021).
* The `parse` method [accepts a leading "+" when parsing
  integers](https://github.com/rust-lang/rust/pull/28826).
* [`AsMut` is implemented for `Vec`](https://github.com/rust-lang/rust/pull/28663).
* The `clone_from` implementations for `String` and `BinaryHeap` [have
  been optimized](https://github.com/rust-lang/rust/pull/28602) and no longer rely on the default impl.
* The `extern "Rust"`, `extern "C"`, `unsafe extern "Rust"` and
  `unsafe extern "C"` function types now [implement `Clone`,
  `PartialEq`, `Eq`, `PartialOrd`, `Ord`, `Hash`, `fmt::Pointer`, and
  `fmt::Debug` for up to 12 arguments](https://github.com/rust-lang/rust/pull/28560).
* [Dropping `Vec`s is much faster in unoptimized builds when the
  element types don't implement `Drop`](https://github.com/rust-lang/rust/pull/28531).
* A bug that caused in incorrect behavior when [combining `VecDeque`
  with zero-sized types](https://github.com/rust-lang/rust/pull/28494) was resolved.
* [`PartialOrd` for slices is faster](https://github.com/rust-lang/rust/pull/28436).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
