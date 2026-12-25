# `std::panic::abort_on_unwind` function

```rust
pub fn abort_on_unwind<F: FnOnce() -> R, R>(f: F) -> R
```

`std::panic::abort_on_unwind`, also `core::panic::abort_on_unwind`. Nightly-only: `abort_unwind`.

Invokes a closure, aborting if the closure unwinds.

When compiled with aborting panics, this function is effectively a no-op.
With unwinding panics, an unwind results in another call into the panic
hook followed by a process abort.

## Notes

Instead of using this function, code should attempt to support unwinding.
Implementing [`Drop`](../ops/drop-trait/drop-trait.md) allows you to restore invariants uniformly in both
return and unwind paths.

If an unwind can lead to logical issues but not soundness issues, you
should allow the unwind. Opting out of [`UnwindSafe`](unwind-safe-and-ref-unwind-safe.md) indicates to your
consumers that they need to consider correctness in the face of unwinds.

If an unwind would be unsound, then this function should be used in order
to prevent unwinds. However, note that `extern "C" fn` will automatically
convert unwinds to aborts, so using this function isn't necessary for FFI.

Source: [`panic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panic.rs#L118).
