# `PanicHookInfo`: `can_unwind`

```rust
#[must_use]
pub fn can_unwind(&self) -> bool
```

`impl<'a> PanicHookInfo<'a>`. Nightly-only: `panic_can_unwind`.

Returns whether the panic handler is allowed to unwind the stack from
the point where the panic occurred.

This is true for most kinds of panics with the exception of panics
caused by trying to unwind out of a `Drop` implementation or a function
whose ABI does not support unwinding.

It is safe for a panic handler to unwind even when this function returns
false, however this will simply cause the panic handler to be called
again.

Source: [`panic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/panic.rs#L182).
