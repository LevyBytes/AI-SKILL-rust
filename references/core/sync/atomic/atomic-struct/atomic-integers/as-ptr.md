# Atomic integers: raw pointer to the value with `as_ptr`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

```rust
pub const fn as_ptr(&self) -> *mut i64
```

`impl Atomic<i64>`. Stable since 1.70.0; const since 1.70.0.

Returns a mutable pointer to the underlying integer.

Doing non-atomic reads and writes on the resulting integer can be a data race.
This method is mostly useful for FFI, where the function signature may use
`*mut i64` instead of `&AtomicI64`.

[Why the `*mut` pointer from a shared reference is safe](../as-ptr.md).

## Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust,ignore
# fn main() {
use std::sync::atomic::AtomicI64;

extern "C" {
    fn my_atomic_op(arg: *mut i64);
}

let atomic = AtomicI64::new(1);

// SAFETY: Safe as long as `my_atomic_op` is atomic.
unsafe {
    my_atomic_op(atomic.as_ptr());
}
# }
```

For `i128` and `u128`:

```rust,ignore
# fn main() {
#![feature(integer_atomics)]

use std::sync::atomic::AtomicI128;

extern "C" {
    fn my_atomic_op(arg: *mut i128);
}

let atomic = AtomicI128::new(1);

// SAFETY: Safe as long as `my_atomic_op` is atomic.
unsafe {
    my_atomic_op(atomic.as_ptr());
}
# }
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
