# `ManuallyDrop`: `drop`

```rust
pub unsafe fn drop(slot: &mut ManuallyDrop<T>)
```

`impl<T: ?Sized> ManuallyDrop<T>`. Stable since 1.20.0; const is nightly-only: `const_drop_in_place`.

Manually drops the contained value.

This is exactly equivalent to calling [`ptr::drop_in_place`](../../ptr/drop-in-place-function.md) with a
pointer to the contained value. As such, unless the contained value is a
packed struct, the destructor will be called in-place without moving the
value, and thus can be used to safely drop [pinned](../../pin/pin-module.md) data.

If you have ownership of the value, you can use [`ManuallyDrop::into_inner`](into-inner-and-take.md#into_inner) instead.

## Safety

This function runs the destructor of the contained value. Other than changes made by
the destructor itself, the memory is left unchanged, and so as far as the compiler is
concerned still holds a bit-pattern which is valid for the type `T`.

However, this "zombie" value should not be exposed to safe code, and this function
should not be called more than once. To use a value after it's been dropped, or drop
a value multiple times, can cause Undefined Behavior (depending on what `drop` does).
This is normally prevented by the type system, but users of `ManuallyDrop` must
uphold those guarantees without assistance from the compiler.

Source: [`manually_drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/manually_drop.rs#L254).
