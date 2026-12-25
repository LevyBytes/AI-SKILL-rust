# `slice`: `rotate_left` and `rotate_right`

## `rotate_left`

```rust
pub const fn rotate_left(&mut self, mid: usize)
```

`impl<T> [T]`. Stable since 1.26.0; const since 1.92.0.

Rotates the slice in-place such that the first `mid` elements of the
slice move to the end while the last `self.len() - mid` elements move to
the front.

After calling `rotate_left`, the element previously at index `mid` will
become the first element in the slice.

### Panics

This function will panic if `mid` is greater than the length of the
slice. Note that `mid == self.len()` does _not_ panic and is a no-op
rotation.

### Complexity

Takes linear (in `self.len()`) time.

### Examples

```rust
let mut a = ['a', 'b', 'c', 'd', 'e', 'f'];
a.rotate_left(2);
assert_eq!(a, ['c', 'd', 'e', 'f', 'a', 'b']);
```

Rotating a subslice:

```rust
let mut a = ['a', 'b', 'c', 'd', 'e', 'f'];
a[1..5].rotate_left(1);
assert_eq!(a, ['a', 'c', 'd', 'e', 'b', 'f']);
```

## `rotate_right`

```rust
pub const fn rotate_right(&mut self, k: usize)
```

`impl<T> [T]`. Stable since 1.26.0; const since 1.92.0.

Rotates the slice in-place such that the first `self.len() - k`
elements of the slice move to the end while the last `k` elements move
to the front.

After calling `rotate_right`, the element previously at index
`self.len() - k` will become the first element in the slice.

### Panics

This function will panic if `k` is greater than the length of the
slice. Note that `k == self.len()` does _not_ panic and is a no-op
rotation.

### Complexity

Takes linear (in `self.len()`) time.

### Examples

```rust
let mut a = ['a', 'b', 'c', 'd', 'e', 'f'];
a.rotate_right(2);
assert_eq!(a, ['e', 'f', 'a', 'b', 'c', 'd']);
```

Rotating a subslice:

```rust
let mut a = ['a', 'b', 'c', 'd', 'e', 'f'];
a[1..5].rotate_right(1);
assert_eq!(a, ['a', 'e', 'b', 'c', 'd', 'f']);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L3901).
