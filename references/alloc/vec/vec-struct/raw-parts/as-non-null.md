# `Vec`: `as_non_null`

```rust
pub const fn as_non_null(&mut self) -> NonNull<T>
```

`impl<T, A: Allocator> Vec<T, A>`. Nightly-only: `vec_as_non_null`; const is nightly-only: `vec_as_non_null`.

Returns a `NonNull` pointer to the vector's buffer, or a dangling
`NonNull` pointer valid for zero sized reads if the vector [didn't allocate](../../vec-module.md#memory-layout).

[The vector must outlive the pointer and must not reallocate](as-ptr.md).

This method guarantees that for the purpose of the aliasing model, this method
does not materialize a reference to the underlying slice, and thus the returned pointer
will remain valid when mixed with other calls to [`as_ptr`](as-ptr.md), [`as_mut_ptr`](as-mut-ptr.md),
and `as_non_null`.
Note that calling other methods that materialize references to the slice,
or references to specific elements you are planning on accessing through this pointer,
may still invalidate this pointer.
See the second example below for how this guarantee can be used.

## Examples

```rust
#![feature(vec_as_non_null)]

// Allocate vector big enough for 4 elements.
let size = 4;
let mut x: Vec<i32> = Vec::with_capacity(size);
let x_ptr = x.as_non_null();

// Initialize elements via raw pointer writes, then set length.
unsafe {
    for i in 0..size {
        x_ptr.add(i).write(i as i32);
    }
    x.set_len(size);
}
assert_eq!(&*x, &[0, 1, 2, 3]);
```

Due to the aliasing guarantee, the following code is legal:

```rust
#![feature(vec_as_non_null)]

unsafe {
    let mut v = vec![0];
    let ptr1 = v.as_non_null();
    ptr1.write(1);
    let ptr2 = v.as_non_null();
    ptr2.write(2);
    // Notably, the write to `ptr2` did *not* invalidate `ptr1`:
    ptr1.write(3);
}
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2039).
