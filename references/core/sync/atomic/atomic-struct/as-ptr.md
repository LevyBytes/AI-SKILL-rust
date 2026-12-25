# `AtomicPtr`: raw pointer to the value with `as_ptr`

```rust
pub const fn as_ptr(&self) -> *mut *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.70.0; const since 1.70.0.

Returns a mutable pointer to the underlying pointer.

Doing non-atomic reads and writes on the resulting pointer can be a data race.
This method is mostly useful for FFI, where the function signature may use
`*mut *mut T` instead of `&AtomicPtr<T>`.

Returning an `*mut` pointer from a shared reference to this atomic is safe because the
atomic types work with interior mutability. All modifications of an atomic change the value
through a shared reference, and can do so safely as long as they use atomic operations. Any
use of the returned raw pointer requires an `unsafe` block and still has to uphold the
requirements of the [memory model](../memory-model-for-atomic-accesses.md#memory-model-for-atomic-accesses).

## Examples

```rust,ignore
use std::sync::atomic::AtomicPtr;

extern "C" {
    fn my_atomic_op(arg: *mut *mut u32);
}

let mut value = 17;
let atomic = AtomicPtr::new(&mut value);

// SAFETY: Safe as long as `my_atomic_op` is atomic.
unsafe {
    my_atomic_op(atomic.as_ptr());
}
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2751).
