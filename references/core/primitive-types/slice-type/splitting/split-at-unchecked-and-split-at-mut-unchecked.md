# `slice`: `split_at_unchecked` and `split_at_mut_unchecked`

## `split_at_unchecked`

```rust
#[must_use]
pub const unsafe fn split_at_unchecked(&self, mid: usize) -> (&[T], &[T])
```

`impl<T> [T]`. Stable since 1.79.0; const since 1.77.0.

Divides one slice into two at an index, without doing bounds checking.

[Which indices each of the two parts holds](split-at-and-split-at-mut.md#split_at).

For a safe alternative see [`split_at`](split-at-and-split-at-mut.md#split_at).

### Safety

Calling this method with an out-of-bounds index is *[undefined behavior](../../../../language/unsafety/behavior-considered-undefined.md)*
even if the resulting reference is not used. The caller has to ensure that
`0 <= mid <= self.len()`.

### Examples

```rust
let v = ['a', 'b', 'c'];

unsafe {
   let (left, right) = v.split_at_unchecked(0);
   assert_eq!(left, []);
   assert_eq!(right, ['a', 'b', 'c']);
}

unsafe {
    let (left, right) = v.split_at_unchecked(2);
    assert_eq!(left, ['a', 'b']);
    assert_eq!(right, ['c']);
}

unsafe {
    let (left, right) = v.split_at_unchecked(3);
    assert_eq!(left, ['a', 'b', 'c']);
    assert_eq!(right, []);
}
```

## `split_at_mut_unchecked`

```rust
#[must_use]
pub const unsafe fn split_at_mut_unchecked(&mut self, mid: usize) -> (&mut [T], &mut [T])
```

`impl<T> [T]`. Stable since 1.79.0; const since 1.83.0.

Divides one mutable slice into two at an index, without doing bounds checking.

[Which indices each of the two parts holds](split-at-and-split-at-mut.md#split_at).

For a safe alternative see [`split_at_mut`](split-at-and-split-at-mut.md#split_at_mut).

### Safety

Calling this method with an out-of-bounds index is *[undefined behavior](../../../../language/unsafety/behavior-considered-undefined.md)*
even if the resulting reference is not used. The caller has to ensure that
`0 <= mid <= self.len()`.

### Examples

```rust
let mut v = [1, 0, 3, 0, 5, 6];
// scoped to restrict the lifetime of the borrows
unsafe {
    let (left, right) = v.split_at_mut_unchecked(2);
    assert_eq!(left, [1, 0]);
    assert_eq!(right, [3, 0, 5, 6]);
    left[1] = 2;
    right[1] = 4;
}
assert_eq!(v, [1, 2, 3, 4, 5, 6]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2049).
