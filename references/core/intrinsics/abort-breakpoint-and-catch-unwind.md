# Intrinsics that stop or catch: `abort`, `breakpoint` and `catch_unwind`

## `abort`

```rust
pub fn abort() -> !
```

`std::intrinsics::abort`, also `core::intrinsics::abort`. Nightly-only: `core_intrinsics`.

Aborts the execution of the process.

Note that, unlike most intrinsics, this is safe to call;
it does not require an `unsafe` block.
Therefore, implementations must not require the user to uphold
any safety invariants.

[`std::process::abort`](../../std/process/abort-function.md) is to be preferred if possible,
as its behavior is more user-friendly and more stable.

The current implementation of `intrinsics::abort` is to invoke an invalid instruction,
on most platforms.
On Unix, the
process will probably terminate with a signal like `SIGABRT`, `SIGILL`, `SIGTRAP`, `SIGSEGV` or
`SIGBUS`.  The precise behavior is not guaranteed and not stable.

The stabilization-track version of this intrinsic is [`core::process::abort_immediate`](../process-module.md#abort_immediate).

## `breakpoint`

```rust
pub fn breakpoint()
```

`std::intrinsics::breakpoint`, also `core::intrinsics::breakpoint`. Nightly-only: `core_intrinsics`.

Executes a breakpoint trap, for inspection by a debugger.

This intrinsic does not have a stable counterpart.

## `catch_unwind`

```rust
pub unsafe fn catch_unwind<Data: Thin>(
    _try_fn: unsafe fn(*mut Data),
    _data: *mut Data,
    _catch_fn: unsafe fn(*mut Data, *mut u8),
) -> bool
```

`std::intrinsics::catch_unwind`, also `core::intrinsics::catch_unwind`. Nightly-only: `core_intrinsics`.

Rust's "try catch" construct for unwinding. Invokes the function pointer `try_fn` with the
data pointer `data`, and calls `catch_fn` if unwinding occurs while `try_fn` runs.
Returns `true` if unwinding occurred and `catch_fn` was called; returns `false` otherwise.

`catch_fn` must not unwind.

The third argument is a function called if an unwind occurs (both Rust `panic` and foreign
unwinds). This function takes the data pointer and a pointer to the target- and
runtime-specific exception object that was caught.

Note that in the case of a foreign unwinding operation, the exception object data may not be
safely usable from Rust, and should not be directly exposed via the standard library. To
prevent unsafe access, the library implementation may either abort the process or present an
opaque error type to the user.

For more information, see the compiler's source, as well as the documentation for the stable
version of this intrinsic, `std::panic::catch_unwind`.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L447).
