# `Variance` trait and the `variance` function

## `Variance` trait

```rust
pub trait Variance: PrivateItems + Default
```

`std::marker::Variance`, also `core::marker::Variance`. Nightly-only: `phantom_variance_markers`.

A marker trait for phantom variance types.

## `variance`

```rust
pub const fn variance<T>() -> T
where
    T: Variance,
```

`std::marker::variance`, also `core::marker::variance`. Nightly-only: `phantom_variance_markers`.

Construct a variance marker; equivalent to [`Default::default`](../../default-trait/implementing-default.md#default).

This type can be any of the following. You generally should not need to explicitly name the
type, however.

- [`PhantomCovariant`](phantom-covariant-struct.md)
- [`PhantomContravariant`](phantom-contravariant-struct.md)
- [`PhantomInvariant`](phantom-invariant-struct.md)
- [`PhantomCovariantLifetime`](phantom-covariant-lifetime-struct.md)
- [`PhantomContravariantLifetime`](phantom-contravariant-lifetime-struct.md)
- [`PhantomInvariantLifetime`](phantom-invariant-lifetime-struct.md)

### Example

```rust
#![feature(phantom_variance_markers)]

use core::marker::{PhantomCovariant, variance};

struct BoundFn<F, P, R>
where
    F: Fn(P) -> R,
{
    function: F,
    parameter: P,
    return_value: PhantomCovariant<R>,
}

let bound_fn = BoundFn {
    function: core::convert::identity,
    parameter: 5u8,
    return_value: variance(),
};
```

Source: [`variance.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker/variance.rs#L244).
