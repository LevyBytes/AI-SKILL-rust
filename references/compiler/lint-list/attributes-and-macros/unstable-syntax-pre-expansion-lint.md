# `unstable_syntax_pre_expansion` lint (warn by default)

The `unstable_syntax_pre_expansion` lint detects the use of unstable
syntax that is discarded during attribute expansion.

## Example

```rust
#[cfg(feature = "nightly")]
macro foo() {}
```

This will produce:

```text
warning: `macro` is experimental
 --> lint_example.rs:3:1
  |
3 | macro foo() {}
  | ^^^^^^^^^^^^^^
  |
  = note: see issue #39412 <https://github.com/rust-lang/rust/issues/39412> for more information
  = help: add `#![feature(decl_macro)]` to the crate attributes to enable
  = note: this compiler was built on 2026-11-25; consider upgrading it if it is out of date
  = warning: unstable syntax can change at any point in the future, causing a hard error!
  = note: for more information, see issue #154045 <https://github.com/rust-lang/rust/issues/154045>
```

## Explanation

The input to active attributes such as `#[cfg]` or procedural macro
attributes is required to be valid syntax. Previously, the compiler only
gated the use of unstable syntax features after resolving `#[cfg]` gates
and expanding procedural macros.

To avoid relying on unstable syntax, move the use of unstable syntax
into a position where the compiler does not parse the syntax, such as a
functionlike macro.

```rust
# #![deny(unstable_syntax_pre_expansion)]

macro_rules! identity {
   ( $($tokens:tt)* ) => { $($tokens)* }
}

#[cfg(feature = "nightly")]
identity! {
   macro foo() {}
}
```

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this
to a hard error in the future. See [issue #154045](https://github.com/rust-lang/rust/issues/154045) for more details.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unstable-syntax-pre-expansion).
