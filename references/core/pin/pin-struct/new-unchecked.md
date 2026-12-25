# `Pin`: `new_unchecked` and its safety contract

## `Pin::new_unchecked`

```rust
pub const unsafe fn new_unchecked(pointer: Ptr) -> Pin<Ptr>
```

`impl<Ptr: Deref> Pin<Ptr>`. Stable since 1.33.0; const since 1.84.0.

Constructs a new `Pin<Ptr>` around a reference to some data of a type that
may or may not implement [`Unpin`](../../marker/unpin-trait.md).

If `pointer` dereferences to an [`Unpin`](../../marker/unpin-trait.md) type, [`Pin::new`](new-and-into-inner.md#new) should be used
instead.

## Safety

This constructor is unsafe because we cannot guarantee that the data
pointed to by `pointer` is pinned. At its core, pinning a value means making the
guarantee that the value's data will not be moved nor have its storage invalidated until
it gets dropped. For a more thorough explanation of pinning, see the [`pin` module docs](../pin-module.md).

If the caller that is constructing this `Pin<Ptr>` does not ensure that the data `Ptr`
points to is pinned, that is a violation of the API contract and may lead to undefined
behavior in later (even safe) operations.

By using this method, you are also making a promise about several trait
implementations of `Ptr` itself, if they exist. Most importantly, they
must not move out of their `self` arguments: `Pin::as_mut` and
`Pin::as_ref` will call `DerefMut::deref_mut` and `Deref::deref` *on the
pointer type `Ptr`* and expect these methods to uphold the pinning
invariants. These requirements are specified in more detail on the
[`PinSafePointer`](../pin-safe-pointer-trait.md) trait, and `Ptr` must abide by the safety
requirements of that trait.

Moreover, by calling this method you promise that the reference `Ptr`
dereferences to will not be moved out of again; in particular, it
must not be possible to obtain a `&mut Ptr::Target` and then
move out of that reference (using, for example [`mem::swap`](../../mem/swap-function.md)).

For example, calling `Pin::new_unchecked` on an `&'a mut T` is unsafe because
while you are able to pin it for the given lifetime `'a`, you have no control
over whether it is kept pinned once `'a` ends, and therefore cannot uphold the
guarantee that a value, once pinned, remains pinned until it is dropped:

```rust
use std::mem;
use std::pin::Pin;

fn move_pinned_ref<T>(mut a: T, mut b: T) {
    unsafe {
        let p: Pin<&mut T> = Pin::new_unchecked(&mut a);
        // This should mean the pointee `a` can never move again.
    }
    mem::swap(&mut a, &mut b); // Potential UB down the road ⚠️
    // The address of `a` changed to `b`'s stack slot, so `a` got moved even
    // though we have previously pinned it! We have violated the pinning API contract.
}
```

A value, once pinned, must remain pinned until it is dropped (unless its type implements
`Unpin`). Because `Pin<&mut T>` does not own the value, dropping the `Pin` will not drop
the value and will not end the pinning contract. So moving the value after dropping the
`Pin<&mut T>` is still a violation of the API contract.

Similarly, calling `Pin::new_unchecked` on an `Rc<T>` is unsafe because there could be
aliases to the same data that are not subject to the pinning restrictions:

```rust
use std::rc::Rc;
use std::pin::Pin;

fn move_pinned_rc<T>(mut x: Rc<T>) {
    // This should mean the pointee can never move again.
    let pin = unsafe { Pin::new_unchecked(Rc::clone(&x)) };
    {
        let p: Pin<&T> = pin.as_ref();
        // ...
    }
    drop(pin);

    let content = Rc::get_mut(&mut x).unwrap(); // Potential UB down the road ⚠️
    // Now, if `x` was the only reference, we have a mutable reference to
    // data that we pinned above, which we could use to move it as we have
    // seen in the previous example. We have violated the pinning API contract.
}
```

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1351).
