# `std::panic::panic_any` function

```rust
pub fn panic_any<M: 'static + Any + Send>(msg: M) -> !
```

`std::panic::panic_any`. Stable since 1.51.0.

Panics the current thread with the given message as the panic payload.

The message can be of any (`Any + Send`) type, not just strings.

The message is wrapped in a `Box<'static + Any + Send>`, which can be
accessed later using [`PanicHookInfo::payload`](panic-hook-info-struct/payload-and-payload-as-str.md#payload).

See the [`panic!`](../macros/panic-macro.md) macro for more information about panicking.

Source: [`panic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/panic.rs#L259).
