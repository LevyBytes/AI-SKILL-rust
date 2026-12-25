# Rust 1.0.0 (2015-05-15): Language

* Several [restrictions have been added to trait coherence](https://github.com/rust-lang/rfcs/blob/master/text/1023-rebalancing-coherence.md) in
  order to make it easier for upstream authors to change traits
  without breaking downstream code.
* Digits of binary and octal literals are [lexed more eagerly](https://github.com/rust-lang/rfcs/blob/master/text/0879-small-base-lexing.md) to
  improve error messages and macro behavior. For example, `0b1234` is
  now lexed as `0b1234` instead of two tokens, `0b1` and `234`.
* Trait bounds [are always invariant](https://github.com/rust-lang/rust/pull/23938), eliminating the need for
  the `PhantomFn` and `MarkerTrait` lang items, which have been
  removed.
* ["-" is no longer a valid character in crate names](https://github.com/rust-lang/rust/pull/23419), the `extern crate "foo" as bar` syntax has been replaced with `extern crate foo as bar`, and Cargo now automatically translates "-" in *package* names
  to underscore for the crate name.
* [Lifetime shadowing is an error](https://github.com/rust-lang/rust/pull/24057).
* [`Send` no longer implies `'static`](https://github.com/rust-lang/rfcs/blob/master/text/0458-send-improvements.md).
* [UFCS now supports trait-less associated paths](https://github.com/rust-lang/rust/pull/22172) like
  `MyType::default()`.
* Primitive types [now have inherent methods](https://github.com/rust-lang/rust/pull/23104),
  obviating the need for extension traits like `SliceExt`.
* Methods with `Self: Sized` in their `where` clause are [considered
  object-safe](https://github.com/rust-lang/rust/pull/22301), allowing many extension traits like
  `IteratorExt` to be merged into the traits they extended.
* You can now [refer to associated types](https://github.com/rust-lang/rust/pull/22512) whose
  corresponding trait bounds appear only in a `where` clause.
* The final bits of [OIBIT landed](https://github.com/rust-lang/rust/pull/21689), meaning that traits
  like `Send` and `Sync` are now library-defined.
* A [Reflect trait](https://github.com/rust-lang/rust/pull/23712) was introduced, which means that
  downcasting via the `Any` trait is effectively limited to concrete
  types. This helps retain the potentially-important "parametricity"
  property: generic code cannot behave differently for different type
  arguments except in minor ways.
* The `unsafe_destructor` feature is now deprecated in favor of the
  [new `dropck`](https://github.com/rust-lang/rfcs/pull/769). This change is a major reduction in unsafe
  code.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
