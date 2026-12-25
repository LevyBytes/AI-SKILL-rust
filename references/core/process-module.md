# `core::process::abort_immediate`

## `process` module

Module `core::process`. Nightly-only: `abort_immediate`.

A module for working with processes.

Most process-related functionality requires std, but [`abort_immediate`](#abort_immediate)
is available on all targets.

## `abort_immediate`

```rust
pub fn abort_immediate() -> !
```

`std::process::abort_immediate`, also `core::process::abort_immediate`. Nightly-only: `abort_immediate`.

Terminates the process in a violent fashion.

The function will never return and will immediately terminate the current
process in a platform specific "abnormal" manner. As a consequence,
no destructors on the current stack or any other thread's stack
will be run, Rust IO buffers (eg, from `BufWriter`) will not be flushed,
and C stdio buffers will not be flushed.

Unlike [`abort`](../std/process/abort-function.md), `abort_immediate` does
not attempt to match C `abort()` or otherwise perform a "clean" abort.
Instead, it emits code that will crash the process with as little overhead
as possible, such as a "halt and catch fire" style instruction. You should
generally prefer using `abort` instead except where the absolute minimum
overhead is required.

### Platform-specific behavior

`abort_immediate` lowers to a trap instruction on *most* architectures; on
some architectures it simply lowers to call the unmangled `abort` function.
The exact behavior is architecture and system dependent.

On bare-metal (no OS) systems the trap instruction usually causes a
*hardware* exception to be raised in a *synchronous* fashion; hardware
exceptions have nothing to do with C++ exceptions and are closer in
semantics to POSIX signals.

On hosted applications (applications running under an OS), the trap
instruction *usually* terminates the whole process with an exit code that
corresponds to `SIGILL` or equivalent, *unless* this signal is handled.
Other signals such as `SIGABRT`, `SIGTRAP`, `SIGSEGV`, and `SIGBUS` may be
produced instead, depending on specifics. This is not an exhaustive list.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/process.rs).
