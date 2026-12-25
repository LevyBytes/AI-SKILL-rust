# Rust 1.0.0 (2015-05-15): Highlights

## Rust 1.0.0

* ~1500 changes, numerous bugfixes

## Highlights

* The vast majority of the standard library is now `#[stable]`. It is
  no longer possible to use unstable features with a stable build of
  the compiler.
* Many popular crates on [crates.io](http://crates.io) now work on the stable release
  channel.
* Arithmetic on basic integer types now [checks for overflow in debug
  builds](https://github.com/rust-lang/rfcs/blob/master/text/0560-integer-overflow.md).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
