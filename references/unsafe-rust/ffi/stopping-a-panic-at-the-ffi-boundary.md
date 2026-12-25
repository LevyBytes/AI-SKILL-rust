# `panic` can be stopped at an ABI boundary, and Catching `panic` preemptively

## `panic` can be stopped at an ABI boundary

```rust
#[unsafe(no_mangle)]
extern "C" fn assert_nonzero(input: u32) {
    assert!(input != 0)
}
```

If `assert_nonzero` is called with the argument `0`, the runtime is guaranteed
to (safely) abort the process, whether or not compiled with `panic=abort`.

## Catching `panic` preemptively

If you are writing Rust code that may panic, and you don't wish to abort the
process if it panics, you must use [`catch_unwind`](../../std/panic/catch-unwind-function.md):

```rust
use std::panic::catch_unwind;

#[unsafe(no_mangle)]
pub extern "C" fn oh_no() -> i32 {
    let result = catch_unwind(|| {
        panic!("Oops!");
    });
    match result {
        Ok(_) => 0,
        Err(_) => 1,
    }
}

fn main() {}
```

Please note that [`catch_unwind`](../../std/panic/catch-unwind-function.md) will only catch unwinding panics, not
those that abort the process. See the documentation of [`catch_unwind`](../../std/panic/catch-unwind-function.md)
for more information.

Source: [`ffi`](https://doc.rust-lang.org/1.100.1/nomicon/ffi.html#panic-can-be-stopped-at-an-abi-boundary).
