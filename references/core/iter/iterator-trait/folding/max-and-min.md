# `Iterator`: `max` and `min`

## `max`

```rust
fn max(self) -> Option<Self::Item>
where
    Self: Sized,
    Self::Item: Ord,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Returns the maximum element of an iterator.

If several elements are equally maximum, the last element is
returned. If the iterator is empty, [`None`](../../../option/option-enum/option-enum.md) is returned.

Note that [`f32`](../../../primitive-types/float-types/f32-type.md)/[`f64`](../../../primitive-types/float-types/f64-type.md) doesn't implement [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md) due to NaN being
incomparable. You can work around this by using [`Iterator::reduce`](reduce.md):

```rust
assert_eq!(
    [2.4, f32::NAN, 1.3]
        .into_iter()
        .reduce(f32::max)
        .unwrap_or(0.),
    2.4
);
```

### Examples

```rust
let a = [1, 2, 3];
let b: [u32; 0] = [];

assert_eq!(a.into_iter().max(), Some(3));
assert_eq!(b.into_iter().max(), None);
```

## `min`

```rust
fn min(self) -> Option<Self::Item>
where
    Self: Sized,
    Self::Item: Ord,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Returns the minimum element of an iterator.

If several elements are equally minimum, the first element is returned.
If the iterator is empty, [`None`](../../../option/option-enum/option-enum.md) is returned.

Note that [`f32`](../../../primitive-types/float-types/f32-type.md)/[`f64`](../../../primitive-types/float-types/f64-type.md) doesn't implement [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md) due to NaN being
incomparable. You can work around this by using [`Iterator::reduce`](reduce.md):

```rust
assert_eq!(
    [2.4, f32::NAN, 1.3]
        .into_iter()
        .reduce(f32::min)
        .unwrap_or(0.),
    1.3
);
```

### Examples

```rust
let a = [1, 2, 3];
let b: [u32; 0] = [];

assert_eq!(a.into_iter().min(), Some(1));
assert_eq!(b.into_iter().min(), None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3247).
