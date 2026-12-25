# `core::autodiff` module: general usage and current limitations

## `core::autodiff` module

Module `core::autodiff`.

Nightly-only: `autodiff`.

This module provides support for automatic differentiation. For precise information on
differences between the `autodiff_forward` and `autodiff_reverse` macros and how to
use them, see their respective documentation.

## General usage

Autodiff macros can be applied to almost all function definitions, see below for examples.
They can be applied to functions accepting structs, arrays, slices, vectors, tuples, and more.

It is possible to apply multiple autodiff macros to the same function. As an example, this can
be helpful to compute the partial derivatives with respect to `x` and `y` independently:

```rust,ignore
#[autodiff_forward(dsquare1, Dual, Const, Dual)]
#[autodiff_forward(dsquare2, Const, Dual, Dual)]
#[autodiff_forward(dsquare3, Active, Active, Active)]
fn square(x: f64, y: f64) -> f64 {
  x * x + 2.0 * y
}
```

We also support autodiff on functions with generic parameters:

```rust,ignore
#[autodiff_forward(generic_derivative, Duplicated, Active)]
fn generic_f<T: std::ops::Mul<Output = T> + Copy>(x: &T) -> T {
 x * x
}
```

or applying autodiff to nested functions:

```rust,ignore
fn outer(x: f64) -> f64 {
  #[autodiff_forward(inner_derivative, Dual, Const)]
  fn inner(y: f64) -> f64 {
    y * y
  }
  inner_derivative(x, 1.0)
}

fn main() {
    assert_eq!(outer(3.14), 6.28);
}
```

The generated function will be available in the same scope as the function differentiated, and
have the same private/pub usability.

## Current limitations:

- Differentiating a function which accepts a `dyn Trait` is currently not supported.
- Builds without `lto="fat"` are not yet supported.
- Builds in debug mode are currently more likely to fail compilation.

Source: [`core`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/lib.rs#L221).
