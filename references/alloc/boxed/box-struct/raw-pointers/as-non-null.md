# `Box`: `as_non_null`

```rust
#[must_use]
pub fn as_non_null(b: &mut Self) -> NonNull<T>
```

`impl<T: ?Sized, A: Allocator> Box<T, A>`. Nightly-only: `box_as_non_null`.

Returns a `NonNull` pointer to the `Box`'s contents.

The caller must ensure that the `Box` outlives the pointer this
function returns, or else it will end up dangling.

This method guarantees that for the purpose of the aliasing model, this method
does not materialize a reference to the underlying memory, and thus the returned pointer
will remain valid when mixed with other calls to [`as_ptr`](as-ptr-and-as-mut-ptr.md#as_ptr), [`as_mut_ptr`](as-ptr-and-as-mut-ptr.md#as_mut_ptr), and `as_non_null`.
Note that calling other methods that materialize references to the memory
may still invalidate this pointer.
See the example below for how this guarantee can be used.

## Examples

Due to the aliasing guarantee, the following code is legal:

```rust
#![feature(box_as_non_null)]

unsafe {
    let mut b = Box::new(0);
    let ptr1 = Box::as_non_null(&mut b);
    ptr1.write(1);
    let ptr2 = Box::as_non_null(&mut b);
    ptr2.write(2);
    // Notably, the write to `ptr2` did *not* invalidate `ptr1`:
    ptr1.write(3);
}
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1943).
