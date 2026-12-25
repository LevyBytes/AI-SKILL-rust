# Rust 1.13.0 (2016-11-10): Stabilized APIs and Libraries

## Stabilized APIs

* [`checked_abs`](../../core/primitive-types/integer-types/sign-and-absolute-value/checked-abs-and-overflowing-abs.md#checked_abs)
* [`wrapping_abs`](../../core/primitive-types/integer-types/sign-and-absolute-value/saturating-abs-and-wrapping-abs.md#wrapping_abs)
* [`overflowing_abs`](../../core/primitive-types/integer-types/sign-and-absolute-value/checked-abs-and-overflowing-abs.md#overflowing_abs)
* [`RefCell::try_borrow`](../../core/cell/ref-cell-struct/borrow-and-try-borrow.md#try_borrow)
* [`RefCell::try_borrow_mut`](../../core/cell/ref-cell-struct/borrow-mut-and-try-borrow-mut.md#try_borrow_mut)

## Libraries

* [Add `assert_ne!` and `debug_assert_ne!`](https://github.com/rust-lang/rust/pull/35074)
* [Make `vec_deque::Drain`, `hash_map::Drain`, and `hash_set::Drain`
  covariant](https://github.com/rust-lang/rust/pull/35354)
* [Implement `AsRef<[T]>` for `std::slice::Iter`](https://github.com/rust-lang/rust/pull/35559)
* [Implement `Debug` for `std::vec::IntoIter`](https://github.com/rust-lang/rust/pull/35707)
* [`CString`: avoid excessive growth just to 0-terminate](https://github.com/rust-lang/rust/pull/35871)
* [Implement `CoerceUnsized` for `{Cell, RefCell, UnsafeCell}`](https://github.com/rust-lang/rust/pull/35627)
* [Use arc4rand on FreeBSD](https://github.com/rust-lang/rust/pull/35884)
* [memrchr: Correct aligned offset computation](https://github.com/rust-lang/rust/pull/35969)
* [Improve Demangling of Rust Symbols](https://github.com/rust-lang/rust/pull/36059)
* [Use monotonic time in condition variables](https://github.com/rust-lang/rust/pull/35048)
* [Implement `Debug` for `std::path::{Components,Iter}`](https://github.com/rust-lang/rust/pull/36101)
* [Implement conversion traits for `char`](https://github.com/rust-lang/rust/pull/35755)
* [Fix illegal instruction caused by overflow in channel cloning](https://github.com/rust-lang/rust/pull/36104)
* [Zero first byte of CString on drop](https://github.com/rust-lang/rust/pull/36264)
* [Inherit overflow checks for sum and product](https://github.com/rust-lang/rust/pull/36372)
* [Add missing Eq implementations](https://github.com/rust-lang/rust/pull/36423)
* [Implement `Debug` for `DirEntry`](https://github.com/rust-lang/rust/pull/36631)
* [When `getaddrinfo` returns `EAI_SYSTEM` retrieve actual error from
  `errno`](https://github.com/rust-lang/rust/pull/36754)
* [`SipHasher`](../../core/hash/sip-hasher-struct.md) is deprecated. Use [`DefaultHasher`](../../std/collections/hash-map/default-hasher-struct.md).
* [Implement more traits for `std::io::ErrorKind`](https://github.com/rust-lang/rust/pull/35911)
* [Optimize BinaryHeap bounds checking](https://github.com/rust-lang/rust/pull/36072)
* [Work around pointer aliasing issue in `Vec::extend_from_slice`,
  `extend_with_element`](https://github.com/rust-lang/rust/pull/36355)
* [Fix overflow checking in unsigned pow()](https://github.com/rust-lang/rust/pull/34942)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
