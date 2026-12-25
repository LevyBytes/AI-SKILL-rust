# Rust 1.27.0 (2018-06-21): Language and Compiler

## Language

- [Removed 'proc' from the reserved keywords list.](https://github.com/rust-lang/rust/pull/49699/) This allows `proc` to
  be used as an identifier.
- [The dyn syntax is now available.](https://github.com/rust-lang/rust/pull/49968/) This syntax is equivalent to the
  bare `Trait` syntax, and should make it clearer when being used in tandem with
  `impl Trait` because it is equivalent to the following syntax:
  `&Trait == &dyn Trait`, `&mut Trait == &mut dyn Trait`, and
  `Box<Trait> == Box<dyn Trait>`.
- [Attributes on generic parameters such as types and lifetimes are
  now stable.](https://github.com/rust-lang/rust/pull/48851/) e.g.
  `fn foo<#[lifetime_attr] 'a, #[type_attr] T: 'a>() {}`
- [The `#[must_use]` attribute can now also be used on functions as well as
  types.](https://github.com/rust-lang/rust/pull/48925/) It provides a lint that by default warns users when the
  value returned by a function has not been used.

## Compiler

- [Added the `armv5te-unknown-linux-musleabi` target.](https://github.com/rust-lang/rust/pull/50423/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
