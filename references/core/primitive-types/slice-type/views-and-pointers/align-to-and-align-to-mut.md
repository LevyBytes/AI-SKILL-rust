# `slice`: `align_to` and `align_to_mut`

## `align_to`

```rust
#[must_use]
pub unsafe fn align_to<U>(&self) -> (&[T], &[U], &[T])
```

`impl<T> [T]`. Stable since 1.30.0.

Transmutes the slice to a slice of another type, ensuring alignment of the types is
maintained.

This method splits the slice into three distinct slices: prefix, correctly aligned middle
slice of a new type, and the suffix slice. The middle part will be as big as possible under
the given alignment constraint and element size.

This method has no purpose when either input element `T` or output element `U` are
zero-sized and will return the original slice without splitting anything.

### Safety

This method is essentially a `transmute` with respect to the elements in the returned
middle slice, so all the usual caveats pertaining to `transmute::<T, U>` also apply here.

### Examples

Basic usage:

```rust
unsafe {
    let bytes: [u8; 7] = [1, 2, 3, 4, 5, 6, 7];
    let (prefix, shorts, suffix) = bytes.align_to::<u16>();
    // less_efficient_algorithm_for_bytes(prefix);
    // more_efficient_algorithm_for_aligned_shorts(shorts);
    // less_efficient_algorithm_for_bytes(suffix);
}
```

## `align_to_mut`

```rust
#[must_use]
pub unsafe fn align_to_mut<U>(&mut self) -> (&mut [T], &mut [U], &mut [T])
```

`impl<T> [T]`. Stable since 1.30.0.

Transmutes the mutable slice to a mutable slice of another type, ensuring alignment of the
types is maintained.

This method splits the slice into three distinct slices: prefix, correctly aligned middle
slice of a new type, and the suffix slice. The middle part will be as big as possible under
the given alignment constraint and element size.

This method has no purpose when either input element `T` or output element `U` are
zero-sized and will return the original slice without splitting anything.

### Safety

This method is essentially a `transmute` with respect to the elements in the returned
middle slice, so all the usual caveats pertaining to `transmute::<T, U>` also apply here.

### Examples

Basic usage:

```rust
unsafe {
    let mut bytes: [u8; 7] = [1, 2, 3, 4, 5, 6, 7];
    let (prefix, shorts, suffix) = bytes.align_to_mut::<u16>();
    // less_efficient_algorithm_for_bytes(prefix);
    // more_efficient_algorithm_for_aligned_shorts(shorts);
    // less_efficient_algorithm_for_bytes(suffix);
}
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L4517).
