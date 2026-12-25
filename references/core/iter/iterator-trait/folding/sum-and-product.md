# `Iterator`: `sum` and `product`

## `sum`

```rust
fn sum<S>(self) -> S
where
    Self: Sized,
    S: Sum<Self::Item>,
```

Provided. Stable since 1.11.0; const is nightly-only: `const_iter`.

Sums the elements of an iterator.

Takes each element, adds them together, and returns the result.

An empty iterator returns the *additive identity* ("zero") of the type,
which is `0` for integers and `-0.0` for floats.

`sum()` can be used to sum any type implementing [`Sum`](../../sum-and-product-traits.md#sum),
including [`Option`](../../../option/option-enum/sum-and-product.md) and [`Result`](../../../result/result-enum/sum-and-product.md).

### Panics

When calling `sum()` and a primitive integer type is being returned, this
method will panic if the computation overflows and overflow checks are
enabled.

### Examples

```rust
let a = [1, 2, 3];
let sum: i32 = a.iter().sum();

assert_eq!(sum, 6);

let b: Vec<f32> = vec![];
let sum: f32 = b.iter().sum();
assert_eq!(sum, -0.0_f32);
```

## `product`

```rust
fn product<P>(self) -> P
where
    Self: Sized,
    P: Product<Self::Item>,
```

Provided. Stable since 1.11.0; const is nightly-only: `const_iter`.

Iterates over the entire iterator, multiplying all the elements.

An empty iterator returns the one value of the type.

`product()` can be used to multiply any type implementing [`Product`](../../sum-and-product-traits.md#product),
including [`Option`](../../../option/option-enum/sum-and-product.md) and [`Result`](../../../result/result-enum/sum-and-product.md).

### Panics

When calling `product()` and a primitive integer type is being returned,
method will panic if the computation overflows and overflow checks are
enabled.

### Examples

```rust
fn factorial(n: u32) -> u32 {
    (1..=n).product()
}
assert_eq!(factorial(0), 1);
assert_eq!(factorial(1), 1);
assert_eq!(factorial(5), 120);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3675).
