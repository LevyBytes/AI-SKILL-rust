# `Pin`: `into_inner_unchecked`

```rust
pub const unsafe fn into_inner_unchecked(pin: Pin<Ptr>) -> Ptr
```

`impl<Ptr: Deref> Pin<Ptr>`. Stable since 1.39.0; const since 1.84.0.

Unwraps this `Pin<Ptr>`, returning the underlying `Ptr`.

## Safety

This function is unsafe. You must guarantee that you will continue to
treat the pointer `Ptr` as pinned after you call this function, so that
the invariants on the `Pin` type can be upheld. If the code using the
resulting `Ptr` does not continue to maintain the pinning invariants that
is a violation of the API contract and may lead to undefined behavior in
later (safe) operations.

Note that you must be able to guarantee that the data pointed to by `Ptr`
will be treated as pinned all the way until its `drop` handler is complete!

*For more information, see the [`pin` module docs](../pin-module.md)*

If the underlying data is [`Unpin`](../../marker/unpin-trait.md), [`Pin::into_inner`](new-and-into-inner.md#into_inner) should be used
instead.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1516).
