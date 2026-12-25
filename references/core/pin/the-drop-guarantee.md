# `std::pin`: the `Drop` guarantee

## Subtle details and the `Drop` guarantee

The purpose of pinning is not *just* to prevent a value from being *moved*, but more
generally to be able to rely on the pinned value *remaining valid **at a specific place*** in
memory.

To do so, pinning a value adds an *additional* invariant that must be upheld in order for use
of the pinned data to be valid, on top of the ones that must be upheld for a non-pinned value
of the same type to be valid:

From the moment a value is pinned by constructing a [`Pin`](pin-struct/pin-struct.md)ning pointer to it, that value
must *remain, **valid***, at that same address in memory, *until its [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) handler is
called.*

There is some subtlety to this which we have not yet talked about in detail. The invariant
described above means that, yes,

1. The value must not be moved out of its location in memory

but it also implies that,

2. The memory location that stores the value must not get invalidated or otherwise repurposed
   during the lifespan of the pinned value until its [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) returns or panics

This point is subtle but required for intrusive data structures to be implemented soundly.

### `Drop` guarantee

There needs to be a way for a pinned value to notify any code that is relying on its pinned
status that it is about to be destroyed. In this way, the dependent code can remove the
pinned value's address from its data structures or otherwise change its behavior with the
knowledge that it can no longer rely on that value existing at the location it was pinned to.

Thus, in any situation where we may want to overwrite a pinned value, that value's [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) must
be called beforehand (unless the pinned value implements [`Unpin`](../marker/unpin-trait.md), in which case we can ignore
all of [`Pin`](pin-struct/pin-struct.md)'s guarantees, as usual).

The most common storage-reuse situations occur when a value on the stack is destroyed as part
of a function return and when heap storage is freed. In both cases, [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) gets run for us
by Rust when using standard safe code. However, for manual heap allocations or otherwise
custom-allocated storage, [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) code must make sure to call [`ptr::drop_in_place`](../ptr/drop-in-place-function.md) before
deallocating and re-using said storage.

In addition, storage "re-use"/invalidation can happen even if no storage is (de-)allocated.
For example, if we had an [`Option`](../option/option-enum/option-enum.md) which contained a `Some(v)` where `v` is pinned, then `v`
would be invalidated by setting that option to `None`.

Similarly, if a [`Vec`](../../alloc/vec/vec-struct/vec-struct.md) was used to store pinned values and [`Vec::set_len`](../../alloc/vec/vec-struct/raw-parts/set-len.md) was used to
manually "kill" some elements of a vector, all of the items "killed" would become invalidated,
which would be *undefined behavior* if those items were pinned.

Both of these cases are somewhat contrived, but it is crucial to remember that [`Pin`](pin-struct/pin-struct.md)ned data
*must* be [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop)ped before it is invalidated; not just to prevent memory leaks, but as a
matter of soundness. As a corollary, the following code can *never* be made safe:

```rust
# use std::mem::ManuallyDrop;
# use std::pin::Pin;
# struct Type;
// Pin something inside a `ManuallyDrop`. This is fine on its own.
let mut pin: Pin<Box<ManuallyDrop<Type>>> = Box::pin(ManuallyDrop::new(Type));

// However, creating a pinning mutable reference to the type *inside*
// the `ManuallyDrop` is not!
let inner: Pin<&mut Type> = unsafe {
    Pin::map_unchecked_mut(pin.as_mut(), |x| &mut **x)
};
```

Because [`mem::ManuallyDrop`](../mem/manually-drop-struct/manually-drop-struct.md) inhibits the destructor of `Type`, it won't get run when the
[`Box<ManuallyDrop<Type>>`](../../alloc/boxed/box-struct/box-struct.md) is dropped, thus violating the drop guarantee of the
[`Pin<&mut Type>>`](pin-struct/pin-struct.md).

Of course, *leaking* memory in such a way that its underlying storage will never get invalidated
or re-used is still fine: [`mem::forget`](../mem/forget-and-forget-unsized.md)ing a [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md) prevents its storage from ever getting
re-used, so the [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) guarantee is still satisfied.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
