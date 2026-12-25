# `Once`: `call_once`

```rust
pub fn call_once<F>(&self, f: F)
where
    F: FnOnce(),
```

`impl Once`. Stable since 1.0.0.

Performs an initialization routine once and only once. The given closure
will be executed if this is the first time `call_once` has been called,
and otherwise the routine will *not* be invoked.

This method will block the calling thread if another initialization
routine is currently running.

When this function returns, it is guaranteed that some initialization
has run and completed (it might not be the closure specified). It is also
guaranteed that any memory writes performed by the executed closure can
be reliably observed by other threads at this point (there is a
happens-before relation between the closure and code executing after the
return).

If the given closure recursively invokes `call_once` on the same [`Once`](once-struct.md)
instance, the exact behavior is not specified: allowed outcomes are
a panic or a deadlock.

## Examples

```rust
use std::sync::Once;

static mut VAL: usize = 0;
static INIT: Once = Once::new();

// Accessing a `static mut` is unsafe much of the time, but if we do so
// in a synchronized fashion (e.g., write once or read all) then we're
// good to go!
//
// This function will only call `expensive_computation` once, and will
// otherwise always return the value returned from the first invocation.
fn get_cached_val() -> usize {
    unsafe {
        INIT.call_once(|| {
            VAL = expensive_computation();
        });
        VAL
    }
}

fn expensive_computation() -> usize {
    // ...
# 2
}
```

## Panics

The closure `f` will only be executed once even if this is called
concurrently amongst many threads. If that closure panics, however, then
it will *poison* this [`Once`](once-struct.md) instance, causing all future invocations of
`call_once` to also panic.

This is similar to [poisoning with mutexes](../poison/mutex-struct/poisoning.md#poisoning), but this mechanism
is guaranteed to never skip panics within `f`.

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once.rs#L157).
