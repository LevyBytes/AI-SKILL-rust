# `std::mem::MaybeDangling` struct

`std::mem::MaybeDangling`, also `core::mem::MaybeDangling`.

```rust
#[repr(transparent)]
pub struct MaybeDangling<P: ?Sized>(/* private fields */);
```

Nightly-only: `maybe_dangling`.

Allows wrapped [references](../../primitive-types/reference-type/reference-type.md) and [boxes](../../../alloc/boxed/box-struct/box-struct.md) to dangle.

That is, if a reference (or a `Box`) is wrapped in `MaybeDangling` (including when in a
(nested) field of a compound type wrapped in `MaybeDangling`), it does not have to follow
pointer aliasing rules or be dereferenceable.

This can be useful when the value can become dangling while the function holding it is still
executing (particularly in concurrent code). As a somewhat absurd example, consider this code:

```rust,no_run
# use std::alloc::{dealloc, Layout};
# use std::mem;

let mut boxed = Box::new(0_u32);
let ptr = Box::as_mut_ptr(&mut boxed);

// Safety: the pointer comes from a box and thus was allocated before; `box` is not used afterwards
unsafe { dealloc(ptr.cast(), Layout::new::<u32>()) };

mem::forget(boxed); // <-- this is UB!
```

Even though the `Box`'s destructor is not run (and thus we don't have a double free bug), this
code is still UB. This is because when moving `boxed` into `forget`, its validity invariants
are asserted, causing UB since the `Box` is dangling. The safety comment is as such wrong, as
moving the `boxed` variable as part of the `forget` call *is* a use.

To fix this we could use `MaybeDangling`:

```rust,no_run
#![feature(maybe_dangling)]
# use std::alloc::{dealloc, Layout};
# use std::mem::{self, MaybeDangling};

let mut boxed = MaybeDangling::new(Box::new(0_u32));
let ptr = Box::as_mut_ptr(boxed.as_mut());

// Safety: the pointer comes from a box and thus was allocated before; `box` is not used afterwards
unsafe { dealloc(ptr.cast(), Layout::new::<u32>()) };

mem::forget(boxed); // <-- this is OK!
```

Note that the bit pattern must still be valid for the wrapped type. That is, [references](../../primitive-types/reference-type/reference-type.md)
(and [boxes](../../../alloc/boxed/box-struct/box-struct.md)) still must be aligned and non-null.

Additionally note that safe code can still assume that the inner value in a `MaybeDangling` is
**not** dangling -- functions like [`as_ref`](as-ref-and-as-mut.md#as_ref) and [`into_inner`](new-and-into-inner.md#into_inner) are safe. It is not sound to
return a dangling reference in a `MaybeDangling` to safe code. However, it *is* sound
to hold such values internally inside your code -- and there's no way to do that without
this type. Note that other types can use this type and thus get the same effect; in particular,
[`ManuallyDrop`](../manually-drop-struct/manually-drop-struct.md) will use `MaybeDangling`.

Note that `MaybeDangling` doesn't prevent drops from being run, which can lead to UB if the
drop observes a dangling value. If you need to prevent drops from being run use [`ManuallyDrop`](../manually-drop-struct/manually-drop-struct.md)
instead.

## Trait implementations

```rust
impl<P: Debug + ?Sized> Debug for MaybeDangling<P>
impl<P: Copy + ?Sized> Copy for MaybeDangling<P>
impl<P: Clone + ?Sized> Clone for MaybeDangling<P>
impl<P: Default + ?Sized> Default for MaybeDangling<P>
impl<T: ?Sized> StructuralPartialEq for MaybeDangling<T>
```

Source: [`maybe_dangling.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_dangling.rs#L73).
