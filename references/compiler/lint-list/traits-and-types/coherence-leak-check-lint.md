# `coherence_leak_check` lint (warn by default)

The `coherence_leak_check` lint detects conflicting implementations of
a trait that are only distinguished by the old leak-check code.

## Example

```rust
trait SomeTrait { }
impl SomeTrait for for<'a> fn(&'a u8) { }
impl<'a> SomeTrait for fn(&'a u8) { }
```

This will produce:

```text
warning: conflicting implementations of trait `SomeTrait` for type `for<'a> fn(&'a u8)`
 --> lint_example.rs:4:1
  |
3 | impl SomeTrait for for<'a> fn(&'a u8) { }
  | ------------------------------------- first implementation here
4 | impl<'a> SomeTrait for fn(&'a u8) { }
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ conflicting implementation for `for<'a> fn(&'a u8)`
  |
  = note: this behavior recently changed as a result of a bug fix; see rust-lang/rust#56105 for details
  = warning: the behavior may change in a future release
  = note: for more information, see issue #56105 <https://github.com/rust-lang/rust/issues/56105>
  = note: `#[warn(coherence_leak_check)]` (part of `#[warn(future_incompatible)]`) on by default
```

## Explanation

In the past, the compiler would accept trait implementations for
identical functions that differed only in where the lifetime binder
appeared. Due to a change in the borrow checker implementation to fix
several bugs, this is no longer allowed. However, since this affects
existing code, this is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this
to a hard error in the future.

Code relying on this pattern should introduce "[newtypes](../../../book/advanced-features/advanced-types/type-safety-with-the-newtype-pattern.md)",
like `struct Foo(for<'a> fn(&'a u8))`.

See [issue #56105](https://github.com/rust-lang/rust/issues/56105) for more details.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#coherence-leak-check).
