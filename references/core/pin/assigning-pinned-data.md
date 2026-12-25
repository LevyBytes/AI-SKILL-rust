# `std::pin`: assigning or swapping pinned data

## "Assigning" pinned data

Although in general it is not valid to swap data or assign through a [`Pin<Ptr>`](pin-struct/pin-struct.md) for the same
reason that reusing a pinned object's memory is invalid, it is possible to do validly when
implemented with special care for the needs of the exact data structure which is being
modified. For example, the assigning function must know how to update all uses of the pinned
address (and any other invariants necessary to satisfy validity for that type). For
[`Unmovable`](examples-of-address-sensitive-types.md#a-self-referential-struct) (from the example above), we could write an assignment function like so:

```rust
# use std::pin::Pin;
# use std::marker::PhantomPinned;
# use std::ptr::NonNull;
# struct Unmovable {
#     data: [u8; 64],
#     slice: NonNull<[u8]>,
#     _pin: PhantomPinned,
# }
#
impl Unmovable {
    // Copies the contents of `src` into `self`, fixing up the self-pointer
    // in the process.
    fn assign(self: Pin<&mut Self>, src: Pin<&mut Self>) {
        unsafe {
            let unpinned_self = Pin::into_inner_unchecked(self);
            let unpinned_src = Pin::into_inner_unchecked(src);
            *unpinned_self = Self {
                data: unpinned_src.data,
                slice: NonNull::from(&mut []),
                _pin: PhantomPinned,
            };

            let data_ptr = unpinned_src.data.as_ptr() as *const u8;
            let slice_ptr = unpinned_src.slice.as_ptr() as *const u8;
            let offset = slice_ptr.offset_from(data_ptr) as usize;
            let len = unpinned_src.slice.as_ptr().len();

            unpinned_self.slice = NonNull::from(&mut unpinned_self.data[offset..offset+len]);
        }
    }
}
```

Even though we can't have the compiler do the assignment for us, it's possible to write
such specialized functions for types that might need it.

Note that it _is_ possible to assign generically through a [`Pin<Ptr>`](pin-struct/pin-struct.md) by way of [`Pin::set()`](pin-struct/set.md).
This does not violate any guarantees, since it will run [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) on the pointee value before
assigning the new value. Thus, the [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) implementation still has a chance to perform the
necessary notifications to dependent values before the memory location of the original pinned
value is overwritten.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
