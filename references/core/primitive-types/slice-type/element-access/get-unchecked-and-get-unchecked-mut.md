# `slice`: `get_unchecked` and `get_unchecked_mut`

## `get_unchecked`

```rust
#[must_use]
pub unsafe fn get_unchecked<I>(&self, index: I) -> &I::Output
where
    I: SliceIndex<Self>,
```

`impl<T> [T]`. Stable since 1.0.0; const is nightly-only: `const_index`.

Returns a reference to an element or subslice, without doing bounds
checking.

For a safe alternative see [`get`](get-and-get-mut.md#get).

### Safety

Calling this method with an out-of-bounds index is *[undefined behavior](../../../../language/unsafety/behavior-considered-undefined.md)*
even if the resulting reference is not used.

You can think of this like `.get(index).unwrap_unchecked()`.  It's UB
to call `.get_unchecked(len)`, even if you immediately convert to a
pointer.  And it's UB to call `.get_unchecked(..len + 1)`,
`.get_unchecked(..=len)`, or similar.

### Examples

```rust
let x = &[1, 2, 4];

unsafe {
    assert_eq!(x.get_unchecked(1), &2);
}
```

## `get_unchecked_mut`

```rust
#[must_use]
pub unsafe fn get_unchecked_mut<I>(&mut self, index: I) -> &mut I::Output
where
    I: SliceIndex<Self>,
```

`impl<T> [T]`. Stable since 1.0.0; const is nightly-only: `const_index`.

Returns a mutable reference to an element or subslice, without doing
bounds checking.

For a safe alternative see [`get_mut`](get-and-get-mut.md#get_mut).

### Safety

Calling this method with an out-of-bounds index is *[undefined behavior](../../../../language/unsafety/behavior-considered-undefined.md)*
even if the resulting reference is not used.

You can think of this like `.get_mut(index).unwrap_unchecked()`.  It's
UB to call `.get_unchecked_mut(len)`, even if you immediately convert
to a pointer.  And it's UB to call `.get_unchecked_mut(..len + 1)`,
`.get_unchecked_mut(..=len)`, or similar.

### Examples

```rust
let x = &mut [1, 2, 4];

unsafe {
    let elem = x.get_unchecked_mut(1);
    *elem = 13;
}
assert_eq!(x, &[1, 13, 4]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L642).
