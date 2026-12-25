# Rust 1.0.0 (2015-05-15): Libraries

* The `thread_local` module [has been renamed to `std::thread`](https://github.com/rust-lang/rfcs/blob/master/text/0909-move-thread-local-to-std-thread.md).
* The methods of `IteratorExt` [have been moved to the `Iterator`
  trait itself](https://github.com/rust-lang/rust/pull/23300).
* Several traits that implement Rust's conventions for type
  conversions, `AsMut`, `AsRef`, `From`, and `Into` have been
  [centralized in the `std::convert` module](https://github.com/rust-lang/rust/pull/23875).
* The `FromError` trait [was removed in favor of `From`](https://github.com/rust-lang/rust/pull/23879).
* The basic sleep function [has moved to
  `std::thread::sleep_ms`](https://github.com/rust-lang/rust/pull/23949).
* The `splitn` function now takes an `n` parameter that represents the
  number of items yielded by the returned iterator [instead of the
  number of 'splits'](https://github.com/rust-lang/rfcs/blob/master/text/0979-align-splitn-with-other-languages.md).
* [On Unix, all file descriptors are `CLOEXEC` by default](https://github.com/rust-lang/rust/pull/24034).
* [Derived implementations of `PartialOrd` now order enums according
  to their explicitly-assigned discriminants](https://github.com/rust-lang/rust/pull/24270).
* [Methods for searching strings are generic over `Pattern`s](https://github.com/rust-lang/rfcs/blob/master/text/0528-string-patterns.md),
  implemented presently by `&char`, `&str`, `FnMut(char) -> bool` and
  some others.
* [In method resolution, object methods are resolved before inherent
  methods](https://github.com/rust-lang/rust/pull/24056).
* [`String::from_str` has been deprecated in favor of the `From` impl,
  `String::from`](https://github.com/rust-lang/rust/pull/24517).
* [`io::Error` implements `Sync`](https://github.com/rust-lang/rust/pull/24133).
* [The `words` method on `&str` has been replaced with
  `split_whitespace`](https://github.com/rust-lang/rfcs/blob/master/text/1054-str-words.md), to avoid answering the tricky question, 'what is
  a word?'
* The new path and IO modules are complete and `#[stable]`. This
  was the major library focus for this cycle.
* The path API was [revised](https://github.com/rust-lang/rust/pull/23229) to normalize `.`,
  adjusting the tradeoffs in favor of the most common usage.
* A large number of remaining APIs in `std` were also stabilized
  during this cycle; about 75% of the non-deprecated API surface
  is now stable.
* The new [string pattern API](https://github.com/rust-lang/rust/pull/22466) landed, which makes
  the string slice API much more internally consistent and flexible.
* A new set of [generic conversion traits](https://github.com/rust-lang/rfcs/pull/529) replaced
  many existing ad hoc traits.
* Generic numeric traits were [completely removed](https://github.com/rust-lang/rust/pull/23549). This
  was made possible thanks to inherent methods for primitive types,
  and the removal gives maximal flexibility for designing a numeric
  hierarchy in the future.
* The `Fn` traits are now related via [inheritance](https://github.com/rust-lang/rust/pull/23282)
  and provide ergonomic [blanket implementations](https://github.com/rust-lang/rust/pull/23895).
* The `Index` and `IndexMut` traits were changed to
  [take the index by value](https://github.com/rust-lang/rust/pull/23601), enabling code like
  `hash_map["string"]` to work.
* `Copy` now [inherits](https://github.com/rust-lang/rust/pull/23860) from `Clone`, meaning that all
  `Copy` data is known to be `Clone` as well.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
