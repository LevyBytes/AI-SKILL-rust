# `slice`: `split_at_checked` and `split_at_mut_checked`

## `split_at_checked`

```rust
#[must_use]
pub const fn split_at_checked(&self, mid: usize) -> Option<(&[T], &[T])>
```

`impl<T> [T]`. Stable since 1.80.0; const since 1.80.0.

Divides one slice into two at an index, returning `None` if the slice is
too short.

If `mid ≤ len` returns a pair of slices where the first will contain all
indices from `[0, mid)` (excluding the index `mid` itself) and the
second will contain all indices from `[mid, len)` (excluding the index
`len` itself).

Otherwise, if `mid > len`, returns `None`.

### Examples

```rust
let v = [1, -2, 3, -4, 5, -6];

{
   let (left, right) = v.split_at_checked(0).unwrap();
   assert_eq!(left, []);
   assert_eq!(right, [1, -2, 3, -4, 5, -6]);
}

{
    let (left, right) = v.split_at_checked(2).unwrap();
    assert_eq!(left, [1, -2]);
    assert_eq!(right, [3, -4, 5, -6]);
}

{
    let (left, right) = v.split_at_checked(6).unwrap();
    assert_eq!(left, [1, -2, 3, -4, 5, -6]);
    assert_eq!(right, []);
}

assert_eq!(None, v.split_at_checked(7));
```

## `split_at_mut_checked`

```rust
#[must_use]
pub const fn split_at_mut_checked(&mut self, mid: usize) -> Option<(&mut [T], &mut [T])>
```

`impl<T> [T]`. Stable since 1.80.0; const since 1.83.0.

Divides one mutable slice into two at an index, returning `None` if the
slice is too short.

If `mid ≤ len` returns a pair of slices where the first will contain all
indices from `[0, mid)` (excluding the index `mid` itself) and the
second will contain all indices from `[mid, len)` (excluding the index
`len` itself).

Otherwise, if `mid > len`, returns `None`.

### Examples

```rust
let mut v = [1, 0, 3, 0, 5, 6];

if let Some((left, right)) = v.split_at_mut_checked(2) {
    assert_eq!(left, [1, 0]);
    assert_eq!(right, [3, 0, 5, 6]);
    left[1] = 2;
    right[1] = 4;
}
assert_eq!(v, [1, 2, 3, 4, 5, 6]);

assert_eq!(None, v.split_at_mut_checked(7));
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2164).
