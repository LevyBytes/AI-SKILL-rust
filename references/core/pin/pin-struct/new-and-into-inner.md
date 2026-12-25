# `Pin`: `new` and `into_inner`

## `new`

```rust
pub const fn new(pointer: Ptr) -> Pin<Ptr>
```

`impl<Ptr: Deref<Target: Unpin>> Pin<Ptr>`. Stable since 1.33.0; const since 1.84.0.

Constructs a new `Pin<Ptr>` around a pointer to some data of a type that
implements [`Unpin`](../../marker/unpin-trait.md).

Unlike `Pin::new_unchecked`, this method is safe because the pointer
`Ptr` dereferences to an [`Unpin`](../../marker/unpin-trait.md) type, which cancels the pinning guarantees.

### Examples

```rust
use std::pin::Pin;

let mut val: u8 = 5;

// Since `val` doesn't care about being moved, we can safely create a "facade" `Pin`
// which will allow `val` to participate in `Pin`-bound apis  without checking that
// pinning guarantees are actually upheld.
let mut pinned: Pin<&mut u8> = Pin::new(&mut val);
```

## `into_inner`

```rust
pub const fn into_inner(pin: Pin<Ptr>) -> Ptr
```

`impl<Ptr: Deref<Target: Unpin>> Pin<Ptr>`. Stable since 1.39.0; const since 1.84.0.

Unwraps this `Pin<Ptr>`, returning the underlying pointer.

Doing this operation safely requires that the data pointed at by this pinning pointer
implements [`Unpin`](../../marker/unpin-trait.md) so that we can ignore the pinning invariants when unwrapping it.

### Examples

```rust
use std::pin::Pin;

let mut val: u8 = 5;
let pinned: Pin<&mut u8> = Pin::new(&mut val);

// Unwrap the pin to get the underlying mutable reference to the value. We can do
// this because `val` doesn't care about being moved, so the `Pin` was just
// a "facade" anyway.
let r = Pin::into_inner(pinned);
assert_eq!(*r, 5);
```

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1181).
