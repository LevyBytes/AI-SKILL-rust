# `Drop`: `pin_drop`

```rust
fn pin_drop(self: Pin<&mut Self>)
```

Provided. Nightly-only: `pin_ergonomics`; const is nightly-only: `const_destruct`.

Execute the destructor for this type, but different to [`Drop::drop`](drop-method-and-explicit-calls.md#drop), it requires `self`
to be pinned.

By implementing this method instead of [`Drop::drop`](drop-method-and-explicit-calls.md#drop), the receiver type [`Pin<&mut Self>`](../../pin/pin-struct/pin-struct.md)
makes sure that the value is pinned until it is deallocated (See [`std::pin` module docs](../../pin/pin-module.md) for
more details), which enables us to support field projections of `Self` type safely.

For types that support pin-projection (i.e., marked with `#[pin_v2]`), this method must be used.

For any type, at least and at most one of [`Drop::drop`](drop-method-and-explicit-calls.md#drop) and `Drop::pin_drop` should be
implemented.

See also [`Drop::drop`](drop-method-and-explicit-calls.md#drop) for more details.

Source: [`drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/drop.rs#L267).
