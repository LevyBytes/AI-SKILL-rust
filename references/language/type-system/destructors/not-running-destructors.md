# Not running destructors: `mem::forget`, `ManuallyDrop` and process exit

r[destructors.forget]

## Manually suppressing destructors

r[destructors.manually-suppressing]

[`core::mem::forget`](../../../core/mem/forget-and-forget-unsized.md) can be used to prevent the destructor of a variable from being run, and [`core::mem::ManuallyDrop`](../../../core/mem/manually-drop-struct/manually-drop-struct.md) provides a wrapper to prevent a variable or field from being dropped automatically.

> [!NOTE]
> Preventing a destructor from being run via [`core::mem::forget`](../../../core/mem/forget-and-forget-unsized.md) or other means is safe even if it has a type that isn't `'static`. Besides the places where destructors are guaranteed to run as defined by this document, types may *not* safely rely on a destructor being run for soundness.

## Process termination without unwinding

r[destructors.process-termination]

There are some ways to terminate the process without [unwinding](../../panic/unwinding-across-ffi-boundaries.md), in which case destructors will not be run.

The standard library provides [`std::process::exit`](../../../std/process/exit-function.md) and [`std::process::abort`](../../../std/process/abort-function.md) to do this explicitly. Additionally, if the [panic handler](../../panic/the-panic-handler-attribute.md) is set to `abort`, panicking will always terminate the process without destructors being run.

There is one additional case to be aware of: when a panic reaches a [non-unwinding ABI boundary](../../items/functions/unwinding-across-abi-boundaries.md), either no destructors will run, or all destructors up until the ABI boundary will run.

Source: [`destructors`](https://doc.rust-lang.org/1.100.1/reference/destructors.html#not-running-destructors).
