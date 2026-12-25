# Rust 1.9.0 (2016-05-26): Language and Performance

## Language

* The `#[deprecated]` attribute when applied to an API will generate
  warnings when used. The warnings may be suppressed with
  `#[allow(deprecated)]`. [RFC 1270](https://github.com/rust-lang/rfcs/blob/master/text/1270-deprecation.md).
* [`fn` item types are zero sized, and each `fn` names a unique
  type](https://github.com/rust-lang/rust/pull/31710). This will break code that transmutes `fn`s, so calling
  `transmute` on a `fn` type will generate a warning for a few cycles,
  then will be converted to an error.
* [Field and method resolution understand visibility, so private
  fields and methods cannot prevent the proper use of public fields
  and methods](https://github.com/rust-lang/rust/pull/31938).
* [The parser considers unicode codepoints in the
  `PATTERN_WHITE_SPACE` category to be whitespace](https://github.com/rust-lang/rust/pull/29734).

## Performance

* [The time complexity of comparing variables for equivalence during type
  unification is reduced from _O_(_n_!) to _O_(_n_)](https://github.com/rust-lang/rust/pull/32062). This leads
  to major compilation time improvement in some scenarios.
* [`ToString` is specialized for `str`, giving it the same performance
  as `to_owned`](https://github.com/rust-lang/rust/pull/32586).
* [Spawning processes with `Command::output` no longer creates extra
  threads](https://github.com/rust-lang/rust/pull/31618).
* [`#[derive(PartialEq)]` and `#[derive(PartialOrd)]` emit less code
  for C-like enums](https://github.com/rust-lang/rust/pull/31977).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
