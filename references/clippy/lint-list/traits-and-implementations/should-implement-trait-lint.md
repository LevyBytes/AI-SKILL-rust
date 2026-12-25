# `clippy::should_implement_trait` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: defining a method that should be implementing a std trait

## What it does

Checks for methods that should live in a trait
implementation of a `std` trait (see [llogiq's blog
post](http://llogiq.github.io/2015/07/30/traits.html) for further
information) instead of an inherent implementation.

## Why is this bad?

Implementing the traits improve ergonomics for users of
the code, often with very little cost. Also people seeing a `mul(...)`
method
may expect `*` to work equally, so you should have good reason to disappoint
them.

## Example

```rust,no_run
struct X;
impl X {
    fn add(&self, other: &X) -> X {
        // ..
# X
    }
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3584).
