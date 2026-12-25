# `std::panic!` macro

```rust
macro_rules! panic {
    ($($arg:tt)*) => { ... };
}
```

`std::panic`. Stable since 1.0.0.

Panics the current thread.

This allows a program to terminate immediately and provide feedback
to the caller of the program.

This macro is the perfect way to assert conditions in example code and in
tests. `panic!` is closely tied with the `unwrap` method of both
[`Option`](../../core/option/option-enum/unwrap.md) and [`Result`](../../core/result/result-enum/unwrap.md) enums. Both implementations call
`panic!` when they are set to [`None`](../../core/option/option-enum/option-enum.md) or [`Err`](../../core/result/result-enum/result-enum.md) variants.

When using `panic!()` you can specify a string payload that is built using
[formatting syntax](../../alloc/fmt/module-and-basic-usage.md). That payload is used when injecting the panic into
the calling Rust thread, causing the thread to panic entirely.

The behavior of the default `std` hook, i.e. the code that runs directly
after the panic is invoked, is to print the message payload to
`stderr` along with the file/line/column information of the `panic!()`
call. You can override the panic hook using [`std::panic::set_hook()`](../panic/set-hook-and-take-hook.md).
Inside the hook a panic can be accessed as a `&dyn Any + Send`,
which contains either a `&str` or `String` for regular `panic!()` invocations.
(Whether a particular invocation contains the payload at type `&str` or `String` is unspecified and can change.)
To panic with a value of another type, [`panic_any`](../panic/panic-any-function.md) can be used.

See also the macro [`compile_error!`](../../core/macros/compile-error-macro.md), for raising errors during compilation.

## Current implementation

If the main thread panics it will terminate all your threads and end your
program with code `101`.

## Examples

```rust,should_panic
# #![allow(unreachable_code)]
panic!();
panic!("this is a terrible mistake!");
panic!("this is a {} {message}", "fancy", message = "message");
std::panic::panic_any(4); // panic with the value of 4 to be collected elsewhere
```

Source: [`macros.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/macros.rs#L17).
