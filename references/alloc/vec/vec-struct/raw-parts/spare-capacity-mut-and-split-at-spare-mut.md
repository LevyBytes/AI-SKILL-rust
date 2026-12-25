# `Vec`: writing into spare capacity with `spare_capacity_mut` and `split_at_spare_mut`

## `spare_capacity_mut`

```rust
pub fn spare_capacity_mut(&mut self) -> &mut [MaybeUninit<T>]
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.60.0; const is nightly-only: `const_heap`.

Returns the remaining spare capacity of the vector as a slice of
`MaybeUninit<T>`.

The returned slice can be used to fill the vector with data (e.g. by
reading from a file) before marking the data as initialized using the
[`set_len`](set-len.md) method.

### Examples

```rust
// Allocate vector big enough for 10 elements.
let mut v = Vec::with_capacity(10);

// Fill in the first 3 elements.
let uninit = v.spare_capacity_mut();
uninit[0].write(0);
uninit[1].write(1);
uninit[2].write(2);

// Mark the first 3 elements of the vector as being initialized.
unsafe {
    v.set_len(3);
}

assert_eq!(&v, &[0, 1, 2]);
```

## `split_at_spare_mut`

```rust
pub const fn split_at_spare_mut(&mut self) -> (&mut [T], &mut [MaybeUninit<T>])
```

`impl<T, A: Allocator> Vec<T, A>`. Nightly-only: `vec_split_at_spare`; const is nightly-only: `const_heap`.

Returns vector content as a slice of `T`, along with the remaining spare
capacity of the vector as a slice of `MaybeUninit<T>`.

The returned spare capacity slice can be used to fill the vector with data
(e.g. by reading from a file) before marking the data as initialized using
the [`set_len`](set-len.md) method.

Note that this is a low-level API, which should be used with care for
optimization purposes. If you need to append data to a `Vec`
you can use [`push`](../adding-elements/push-and-push-mut.md#push), [`extend`](../vec-struct.md), [`extend_from_slice`](../adding-elements/extend-from-slice-and-extend.md#extend_from_slice),
[`extend_from_within`](../adding-elements/extend-from-within.md), [`insert`](../adding-elements/insert-and-insert-mut.md#insert), [`append`](../adding-elements/append.md), [`resize`](../adding-elements/resize-and-resize-with.md#resize) or
[`resize_with`](../adding-elements/resize-and-resize-with.md#resize_with), depending on your exact needs.

### Examples

```rust
#![feature(vec_split_at_spare)]

let mut v = vec![1, 1, 2];

// Reserve additional space big enough for 10 elements.
v.reserve(10);

let (init, uninit) = v.split_at_spare_mut();
let sum = init.iter().copied().sum::<u32>();

// Fill in the next 4 elements.
uninit[0].write(sum);
uninit[1].write(sum * 2);
uninit[2].write(sum * 3);
uninit[3].write(sum * 4);

// Mark the 4 elements of the vector as being initialized.
unsafe {
    let len = v.len();
    v.set_len(len + 4);
}

assert_eq!(&v, &[1, 1, 2, 4, 8, 12, 16]);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3256).
