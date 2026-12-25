# `slice`: `split_at` and `split_at_mut`

## `split_at`

```rust
#[must_use]
pub const fn split_at(&self, mid: usize) -> (&[T], &[T])
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.71.0.

Divides one slice into two at an index.

The first will contain all indices from `[0, mid)` (excluding
the index `mid` itself) and the second will contain all
indices from `[mid, len)` (excluding the index `len` itself).

### Panics

Panics if `mid > len`.  For a non-panicking alternative see
[`split_at_checked`](split-at-checked-and-split-at-mut-checked.md#split_at_checked).

### Examples

```rust
let v = ['a', 'b', 'c'];

{
   let (left, right) = v.split_at(0);
   assert_eq!(left, []);
   assert_eq!(right, ['a', 'b', 'c']);
}

{
    let (left, right) = v.split_at(2);
    assert_eq!(left, ['a', 'b']);
    assert_eq!(right, ['c']);
}

{
    let (left, right) = v.split_at(3);
    assert_eq!(left, ['a', 'b', 'c']);
    assert_eq!(right, []);
}
```

## `split_at_mut`

```rust
#[must_use]
pub const fn split_at_mut(&mut self, mid: usize) -> (&mut [T], &mut [T])
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.83.0.

Divides one mutable slice into two at an index.

The first will contain all indices from `[0, mid)` (excluding
the index `mid` itself) and the second will contain all
indices from `[mid, len)` (excluding the index `len` itself).

### Panics

Panics if `mid > len`.  For a non-panicking alternative see
[`split_at_mut_checked`](split-at-checked-and-split-at-mut-checked.md#split_at_mut_checked).

### Examples

```rust
let mut v = [1, 0, 3, 0, 5, 6];
let (left, right) = v.split_at_mut(2);
assert_eq!(left, [1, 0]);
assert_eq!(right, [3, 0, 5, 6]);
left[1] = 2;
right[1] = 4;
assert_eq!(v, [1, 2, 3, 4, 5, 6]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L1963).
