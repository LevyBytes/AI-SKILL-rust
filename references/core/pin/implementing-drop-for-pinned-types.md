# `std::pin`: implementing `Drop` for address-sensitive types and pinning pointers

## Implementing an address-sensitive type.

This section goes into detail on important considerations for implementing your own
address-sensitive types, which are different from merely using [`Pin<Ptr>`](pin-struct/pin-struct.md) in a generic
way.

## Implementing [`Drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) for types with address-sensitive states

The [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) function takes [`&mut self`](../primitive-types/reference-type/reference-type.md), but this is called *even if that `self` has been
pinned*! Implementing [`Drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) for a type with address-sensitive states requires some care, because if `self` was
indeed in an address-sensitive state before [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) was called, it is as if the compiler
automatically called [`Pin::get_unchecked_mut`](../primitive-types/reference-type/get-mut-and-get-unchecked-mut-on-pin.md#get_unchecked_mut).

This can never cause a problem in purely safe code because creating a pinning pointer to
a type which has address-sensitive states (and thus does not implement `Unpin`) requires `unsafe`,
but it is important to note that choosing to take advantage of pinning-related guarantees
to justify validity in the implementation of your type has consequences for that type's
[`Drop`](../ops/drop-trait/drop-trait.md) implementation as well: if an element of your type could have been pinned,
you must treat [`Drop`](../ops/drop-trait/drop-trait.md) as implicitly taking [`self: Pin<&mut Self>`](pin-struct/pin-struct.md).

You should implement [`Drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) as follows:

```rust,no_run
# use std::pin::Pin;
# struct Type;
impl Drop for Type {
    fn drop(&mut self) {
        // `new_unchecked` is okay because we know this value is never used
        // again after being dropped.
        inner_drop(unsafe { Pin::new_unchecked(self)});
        fn inner_drop(this: Pin<&mut Type>) {
            // Actual drop code goes here.
        }
    }
}
```

The function `inner_drop` has the signature that [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) *should* have in this situation.
This makes sure that you do not accidentally use `self`/`this` in a way that is in conflict
with pinning's invariants.

Moreover, if your type is [`#[repr(packed)]`](../../unsafe-rust/data-layout/repr-c.md), the compiler will automatically
move fields around to be able to drop them. It might even do
that for fields that happen to be sufficiently aligned. As a consequence, you cannot use
pinning with a [`#[repr(packed)]`](../../unsafe-rust/data-layout/repr-c.md) type.

### Implementing [`Drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) for pointer types which will be used as [`Pin`](pin-struct/pin-struct.md)ning pointers

It should further be noted that creating a pinning pointer of some type `Ptr` *also* carries
with it implications on the way that `Ptr` type must implement [`Drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop)
(as well as [`Deref`](../ops/deref-trait/deref-trait-and-example.md#deref) and [`DerefMut`](../ops/deref-trait/deref-mut-trait.md))! When implementing a pointer type that may be used as
a pinning pointer, you must also take the same care described above not to *move* out of or
otherwise invalidate the pointee during [`Drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop), [`Deref`](../ops/deref-trait/deref-trait-and-example.md#deref), or [`DerefMut`](../ops/deref-trait/deref-mut-trait.md)
implementations.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
