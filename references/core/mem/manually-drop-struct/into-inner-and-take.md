# `ManuallyDrop`: taking the value out with `into_inner` and `take`

## `into_inner`

```rust
pub const fn into_inner(slot: ManuallyDrop<T>) -> T
```

`impl<T> ManuallyDrop<T>`. Stable since 1.20.0; const since 1.32.0.

Extracts the value from the `ManuallyDrop` container.

This allows the value to be dropped again.

### Examples

```rust
use std::mem::ManuallyDrop;
let x = ManuallyDrop::new(Box::new(()));
let _: Box<()> = ManuallyDrop::into_inner(x); // This drops the `Box`.
```

## `take`

```rust
#[must_use = "if you don't need the value, you can use `ManuallyDrop::drop` instead"]
pub unsafe fn take(slot: &mut ManuallyDrop<T>) -> T
```

`impl<T> ManuallyDrop<T>`. Stable since 1.42.0; const is nightly-only: `const_manually_drop_take`.

Takes the value from the `ManuallyDrop<T>` container out.

This method is primarily intended for moving out values in drop.
Instead of using [`ManuallyDrop::drop`](drop.md) to manually drop the value,
you can use this method to take the value and use it however desired.

Whenever possible, it is preferable to use [`into_inner`](#into_inner)
instead, which prevents duplicating the content of the `ManuallyDrop<T>`.

### Safety

This function semantically moves out the contained value without preventing further usage,
leaving the state of this container unchanged.
It is your responsibility to ensure that this `ManuallyDrop` is not used again.

Source: [`manually_drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/manually_drop.rs#L198).
