# `std::alloc::handle_alloc_error` function

```rust
pub fn handle_alloc_error(layout: Layout) -> !
```

`std::alloc::handle_alloc_error`, also `alloc::alloc::handle_alloc_error`. Stable since 1.28.0; const is nightly-only: `const_alloc_error`.

Signals a memory allocation error.

Callers of memory allocation APIs wishing to cease execution
in response to an allocation error are encouraged to call this function,
rather than directly invoking [`panic!`](../../core/macros/panic-macro-and-examples.md) or similar.

This function is guaranteed to diverge (not return normally with a value), but depending on
global configuration, it may either panic (resulting in unwinding or aborting as per
configuration for all panics), or abort the process (with no unwinding).

The default behavior is:

 * If the binary links against `std` (typically the case), then
  print a message to standard error and abort the process.
  This behavior can be replaced with [`set_alloc_error_hook`](../../std/alloc/alloc-error-hook.md) and [`take_alloc_error_hook`](../../std/alloc/alloc-error-hook.md).
  Future versions of Rust may panic by default instead.

* If the binary does not link against `std` (all of its crates are marked
  [`#![no_std]`](../../language/names/preludes/extern-prelude-and-no-std.md#the-no_std-attribute)), then call [`panic!`](../../core/macros/panic-macro-and-examples.md) with a message.
  [The panic handler](../../language/the-global-allocator-attribute.md) applies as to any panic.

Source: [`alloc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/alloc.rs#L669).
