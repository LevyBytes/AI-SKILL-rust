# `array`: `split_array_ref` and `split_array_mut`

## `split_array_ref`

```rust
pub fn split_array_ref<const M: usize>(&self) -> (&[T; M], &[T])
```

`impl<T, const N: usize> [T; N]`. Nightly-only: `split_array`.

Divides one array reference into two at an index.

The first will contain all indices from `[0, M)` (excluding
the index `M` itself) and the second will contain all
indices from `[M, N)` (excluding the index `N` itself).

### Panics

Panics if `M > N`.

### Examples

```rust
#![feature(split_array)]

let v = [1, 2, 3, 4, 5, 6];

{
   let (left, right) = v.split_array_ref::<0>();
   assert_eq!(left, &[]);
   assert_eq!(right, &[1, 2, 3, 4, 5, 6]);
}

{
    let (left, right) = v.split_array_ref::<2>();
    assert_eq!(left, &[1, 2]);
    assert_eq!(right, &[3, 4, 5, 6]);
}

{
    let (left, right) = v.split_array_ref::<6>();
    assert_eq!(left, &[1, 2, 3, 4, 5, 6]);
    assert_eq!(right, &[]);
}
```

## `split_array_mut`

```rust
pub fn split_array_mut<const M: usize>(&mut self) -> (&mut [T; M], &mut [T])
```

`impl<T, const N: usize> [T; N]`. Nightly-only: `split_array`.

Divides one mutable array reference into two at an index.

The first will contain all indices from `[0, M)` (excluding
the index `M` itself) and the second will contain all
indices from `[M, N)` (excluding the index `N` itself).

### Panics

Panics if `M > N`.

### Examples

```rust
#![feature(split_array)]

let mut v = [1, 0, 3, 0, 5, 6];
let (left, right) = v.split_array_mut::<2>();
assert_eq!(left, &mut [1, 0][..]);
assert_eq!(right, &mut [3, 0, 5, 6]);
left[1] = 2;
right[1] = 4;
assert_eq!(v, [1, 2, 3, 4, 5, 6]);
```

Source: [`array`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/mod.rs#L792).
