# Rust 1.14.0 (2016-12-22): Compatibility Notes

* [A number of forward-compatibility lints used by the compiler
  to gradually introduce language changes have been converted
  to deny by default](https://github.com/rust-lang/rust/pull/36894):
  - ["use of inaccessible extern crate erroneously allowed"](https://github.com/rust-lang/rust/issues/36886)
  - ["type parameter default erroneously allowed in invalid location"](https://github.com/rust-lang/rust/issues/36887)
  - ["detects super or self keywords at the beginning of global path"](https://github.com/rust-lang/rust/issues/36888)
  - ["two overlapping inherent impls define an item with the same name
    were erroneously allowed"](https://github.com/rust-lang/rust/issues/36889)
  - ["floating-point constants cannot be used in patterns"](https://github.com/rust-lang/rust/issues/36890)
  - ["constants of struct or enum type can only be used in a pattern if
     the struct or enum has `#[derive(PartialEq, Eq)]`"](https://github.com/rust-lang/rust/issues/36891)
  - ["lifetimes or labels named `'_` were erroneously allowed"](https://github.com/rust-lang/rust/issues/36892)
* [Prohibit patterns in trait methods without bodies](https://github.com/rust-lang/rust/pull/37378)
* [The atomic `Ordering` enum may not be matched exhaustively](https://github.com/rust-lang/rust/pull/37351)
* [Future-proofing `#[no_link]` breaks some obscure cases](https://github.com/rust-lang/rust/pull/37247)
* [The `$crate` macro variable is accepted in fewer locations](https://github.com/rust-lang/rust/pull/37213)
* [Impls specifying extra region requirements beyond the trait
  they implement are rejected](https://github.com/rust-lang/rust/pull/37167)
* [Enums may not be unsized](https://github.com/rust-lang/rust/pull/37111). Unsized enums are intended to
  work but never have. For now they are forbidden.
* [Enforce the shadowing restrictions from RFC 1560 for today's macros](https://github.com/rust-lang/rust/pull/36767)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
