# Rust 1.17.0 (2017-04-27): Language and Compiler

## Language

* [The lifetime of statics and consts defaults to `'static`](https://github.com/rust-lang/rust/pull/39265). [RFC 1623](https://github.com/rust-lang/rfcs/blob/master/text/1623-static.md)
* [Fields of structs may be initialized without duplicating the field/variable
  names](https://github.com/rust-lang/rust/pull/39761). [RFC 1682](https://github.com/rust-lang/rfcs/blob/master/text/1682-field-init-shorthand.md)
* [`Self` may be included in the `where` clause of `impls`](https://github.com/rust-lang/rust/issues/38864). [RFC 1647](https://github.com/rust-lang/rfcs/blob/master/text/1647-allow-self-in-where-clauses.md)
* [When coercing to an unsized type lifetimes must be equal](https://github.com/rust-lang/rust/pull/40319). That is,
  there is no subtyping between `T` and `U` when `T: Unsize<U>`. For example,
  coercing `&mut [&'a X; N]` to `&mut [&'b X]` requires `'a` be equal to
  `'b`. Soundness fix.
* [Values passed to the indexing operator, `[]`, automatically coerce](https://github.com/rust-lang/rust/pull/40166)
* [Static variables may contain references to other statics](https://github.com/rust-lang/rust/pull/40027)

## Compiler

* [Exit quickly on only `--emit dep-info`](https://github.com/rust-lang/rust/pull/40336)
* [Make `-C relocation-model` more correctly determine whether the linker
  creates a position-independent executable](https://github.com/rust-lang/rust/pull/40245)
* [Add `-C overflow-checks` to directly control whether integer overflow
  panics](https://github.com/rust-lang/rust/pull/40037)
* [The rustc type checker now checks items on demand instead of in a single
  in-order pass](https://github.com/rust-lang/rust/pull/40008). This is mostly an internal refactoring in support of
  future work, including incremental type checking, but also resolves [RFC
  1647](https://github.com/rust-lang/rfcs/blob/master/text/1647-allow-self-in-where-clauses.md), allowing `Self` to appear in `impl` `where` clauses.
* [Optimize vtable loads](https://github.com/rust-lang/rust/pull/39995)
* [Turn off vectorization for Emscripten targets](https://github.com/rust-lang/rust/pull/39990)
* [Provide suggestions for unknown macros imported with `use`](https://github.com/rust-lang/rust/pull/39953)
* [Fix ICEs in path resolution](https://github.com/rust-lang/rust/pull/39939)
* [Strip exception handling code on Emscripten when `panic=abort`](https://github.com/rust-lang/rust/pull/39193)
* [Add clearer error message using `&str + &str`](https://github.com/rust-lang/rust/pull/39116)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
