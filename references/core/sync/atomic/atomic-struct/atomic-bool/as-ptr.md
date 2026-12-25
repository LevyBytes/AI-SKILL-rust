# `AtomicBool`: raw pointer to the value with `as_ptr`

```rust
pub const fn as_ptr(&self) -> *mut bool
```

`impl Atomic<bool>`. Stable since 1.70.0; const since 1.70.0.

Returns a mutable pointer to the underlying [`bool`](../../../../primitive-types/bool-type/bool-type.md).

Doing non-atomic reads and writes on the resulting boolean can be a data race.
This method is mostly useful for FFI, where the function signature may use
`*mut bool` instead of `&AtomicBool`.

[Why the `*mut` pointer from a shared reference is safe](../as-ptr.md).

## Examples

```rust,ignore
# fn main() {
use std::sync::atomic::AtomicBool;

extern "C" {
    fn my_atomic_op(arg: *mut bool);
}

let mut atomic = AtomicBool::new(true);
unsafe {
    my_atomic_op(atomic.as_ptr());
}
# }
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1420).
