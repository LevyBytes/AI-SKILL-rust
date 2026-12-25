# `slice`: `as_ptr` and `as_mut_ptr`

## `as_ptr`

```rust
#[must_use]
pub const fn as_ptr(&self) -> *const T
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.32.0.

Returns a raw pointer to the slice's buffer.

The caller must ensure that the slice outlives the pointer this
function returns, or else it will end up dangling.

The caller must also ensure that the memory the pointer (non-transitively) points to
is never written to (except inside an `UnsafeCell`) using this pointer or any pointer
derived from it. If you need to mutate the contents of the slice, use [`as_mut_ptr`](#as_mut_ptr).

Modifying the container referenced by this slice may cause its buffer
to be reallocated, which would also make any pointers to it invalid.

### Examples

```rust
let x = &[1, 2, 4];
let x_ptr = x.as_ptr();

unsafe {
    for i in 0..x.len() {
        assert_eq!(x.get_unchecked(i), &*x_ptr.add(i));
    }
}
```

## `as_mut_ptr`

```rust
#[must_use]
pub const fn as_mut_ptr(&mut self) -> *mut T
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.61.0.

Returns an unsafe mutable pointer to the slice's buffer.

The caller must ensure that the slice outlives the pointer this
function returns, or else it will end up dangling.

Modifying the container referenced by this slice may cause its buffer
to be reallocated, which would also make any pointers to it invalid.

### Examples

```rust
let x = &mut [1, 2, 4];
let x_ptr = x.as_mut_ptr();

unsafe {
    for i in 0..x.len() {
        *x_ptr.add(i) += 2;
    }
}
assert_eq!(x, &[3, 4, 6]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L730).
