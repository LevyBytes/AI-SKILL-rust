# `std::panic::update_hook` function

```rust
pub fn update_hook<F>(hook_fn: F)
where
    F: Fn(&(dyn Fn(&PanicHookInfo<'_>) + Send + Sync + 'static), &PanicHookInfo<'_>) + Sync + Send + 'static,
```

`std::panic::update_hook`. Nightly-only: `panic_update_hook`.

Atomic combination of [`take_hook`](set-hook-and-take-hook.md) and [`set_hook`](set-hook-and-take-hook.md). Use this to replace the panic handler with
a new panic handler that does something and then executes the old handler.

## Panics

Panics if called from a panicking thread.

## Examples

The following will print the custom message, and then the normal output of panic.

```rust,should_panic
#![feature(panic_update_hook)]
use std::panic;

// Equivalent to
// let prev = panic::take_hook();
// panic::set_hook(Box::new(move |info| {
//     println!("...");
//     prev(info);
// }));
panic::update_hook(move |prev, info| {
    println!("Print custom message and execute panic handler as usual");
    prev(info);
});

panic!("Custom and then normal");
```

Source: [`panicking.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/panicking.rs#L219).
