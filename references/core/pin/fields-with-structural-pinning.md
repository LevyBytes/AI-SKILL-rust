# `std::pin`: projections to structurally pinned fields

## Choosing pinning *to be* structural for `field`...

The other option is to decide that pinning is "structural" for `field`,
meaning that if the struct is pinned then so is the field.

This allows writing a projection that creates a [`Pin<&mut Field>`](pin-struct/pin-struct.md), thus
witnessing that the field is pinned:

```rust,no_run
# use std::pin::Pin;
# type Field = i32;
# struct Struct { field: Field }
impl Struct {
    fn field(self: Pin<&mut Self>) -> Pin<&mut Field> {
        // This is okay because `field` is pinned when `self` is.
        unsafe { self.map_unchecked_mut(|s| &mut s.field) }
    }
}
```

Structural pinning comes with a few extra requirements:

1.  *Structural [`Unpin`](../marker/unpin-trait.md).* A struct can be [`Unpin`](../marker/unpin-trait.md) only if all of its
    structurally-pinned fields are, too. This is [`Unpin`](../marker/unpin-trait.md)'s behavior by default.
    However, as a library author, it is your responsibility not to write something like
    [`impl<T> Unpin for Struct<T> {}`](../marker/unpin-trait.md) and then offer a method that provides
    structural pinning to an inner field of `T`, which may not be [`Unpin`](../marker/unpin-trait.md)! (Adding *any*
    projection operation requires unsafe code, so the fact that [`Unpin`](../marker/unpin-trait.md) is a safe trait does
    not break the principle that you only have to worry about any of this if you use
    [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md))

2.  *Pinned Destruction.* As discussed [above](implementing-drop-for-pinned-types.md#implementing-drop-for-types-with-address-sensitive-states), [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) takes
    [`&mut self`](../primitive-types/reference-type/reference-type.md), but the struct (and hence its fields) might have been pinned
    before. The destructor must be written as if its argument was
    [`self: Pin<&mut Self>`](pin-struct/pin-struct.md), instead.

    As a consequence, the struct *must not* be [`#[repr(packed)]`](../../unsafe-rust/data-layout/repr-c.md).

3.  *Structural Notice of Destruction.* You must uphold the
    [`Drop` guarantee](the-drop-guarantee.md#subtle-details-and-the-drop-guarantee): once your struct is pinned, the struct's storage cannot
    be re-used without calling the structurally-pinned fields' destructors, as well.

    This can be tricky, as witnessed by [`VecDeque<T>`](../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md): the destructor of [`VecDeque<T>`](../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md)
    can fail to call [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) on all elements if one of the destructors panics. This violates
    the [`Drop` guarantee](the-drop-guarantee.md#subtle-details-and-the-drop-guarantee), because it can lead to elements being deallocated
    without their destructor being called.

    [`VecDeque<T>`](../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md) has no pinning projections, so its destructor is sound. If it wanted
    to provide such structural pinning, its destructor would need to abort the process if any
    of the destructors panicked.

4.  You must not offer any other operations that could lead to data being *moved* out of
    the structural fields when your type is pinned. For example, if the struct contains an
    [`Option<T>`](../option/option-enum/option-enum.md) and there is a [`take`](../option/option-enum/take-and-take-if.md#take)-like operation with type
    [`fn(Pin<&mut Struct<T>>) -> Option<T>`](pin-struct/pin-struct.md),
    then that operation can be used to move a `T` out of a pinned `Struct<T>` – which
    means pinning cannot be structural for the field holding this data.

    For a more complex example of moving data out of a pinned type,
    imagine if [`RefCell<T>`](../cell/ref-cell-struct/ref-cell-struct.md) had a method
    [`fn get_pin_mut(self: Pin<&mut Self>) -> Pin<&mut T>`](pin-struct/pin-struct.md).
    Then we could do the following:
    ```rust,compile_fail
    fn exploit_ref_cell<T>(mut rc: Pin<&mut RefCell<T>>) {
        // Here we get pinned access to the `T`.
        let _: Pin<&mut T> = rc.as_mut().get_pin_mut();

        // And here we have `&mut T` to the same data.
        let shared: &RefCell<T> = rc.into_ref().get_ref();
        let mut borrow = shared.borrow_mut();
        let content = &mut *borrow;
    }
    ```
    This is catastrophic: it means we can first pin the content of the
    [`RefCell<T>`](../cell/ref-cell-struct/ref-cell-struct.md) (using [`RefCell::get_pin_mut`](../cell/ref-cell-struct/ref-cell-struct.md)) and then move that
    content using the mutable reference we got later.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
