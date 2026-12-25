# `float_literal_f32_fallback` lint (warn by default)

The `float_literal_f32_fallback` lint detects situations where the type of an unsuffixed
float literal falls back to `f32` instead of `f64` to avoid a compilation error. This occurs
when there is a trait bound `f32: From<T>` (or equivalent, such as `T: Into<f32>`) and the
literal is inferred to have the same type as `T`.

## Example

```rust
fn foo(x: impl Into<f32>) -> f32 {
    x.into()
}

fn main() {
    dbg!(foo(2.5));
}
```

This will produce:

```text
warning: falling back to `f32` as the trait bound `f32: From<f64>` is not satisfied
 --> lint_example.rs:6:14
  |
6 |     dbg!(foo(2.5));
  |              ^^^ help: explicitly specify the type as `f32`: `2.5_f32`
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #154024 <https://github.com/rust-lang/rust/issues/154024>
  = note: `#[warn(float_literal_f32_fallback)]` (part of `#[warn(future_incompatible)]`) on by default
```

## Explanation

Rust allows traits that are only implemented for a single floating point type to guide type
inference for floating point literals. This used to apply in the case of `f32: From<T>`
(where `T` was inferred to be the same type as a floating point literal), as the only
floating point type impl was `f32: From<f32>`. However, as Rust is in the process of adding
support for `f16`, there are now two implementations for floating point types:
`f32: From<f16>` and `f32: From<f32>`. This means that the trait bound `f32: From<T>` can no
longer guide inference for the type of the floating point literal. The default fallback for
unsuffixed floating point literals is `f64`. As `f32` does not implement `From<f64>`,
falling back to `f64` would cause a compilation error; therefore, the float type fallback
has been tempoarily adjusted to fallback to `f32` in this scenario.

The lint will automatically provide a machine-applicable suggestion to add a `_f32` suffix
to the literal, which will fix the problem.

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a hard error in the future. See
[issue #154024](https://github.com/rust-lang/rust/issues/154024) for more details.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#float-literal-f32-fallback).
