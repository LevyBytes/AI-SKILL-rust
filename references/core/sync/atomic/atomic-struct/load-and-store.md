# `AtomicPtr`: reading and writing with `load` and `store`

## `load` for `Atomic<*mut T>`

```rust
pub fn load(&self, order: Ordering) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

Loads a value from the pointer.

`load` takes an [`Ordering`](../ordering-enum.md) argument which describes the memory ordering
of this operation. Possible values are [`SeqCst`](../ordering-enum.md), [`Acquire`](../ordering-enum.md) and [`Relaxed`](../ordering-enum.md).

### Panics

Panics if `order` is [`Release`](../ordering-enum.md) or [`AcqRel`](../ordering-enum.md).

### Examples

```rust
use std::sync::atomic::{AtomicPtr, Ordering};

let ptr = &mut 5;
let some_ptr = AtomicPtr::new(ptr);

let value = some_ptr.load(Ordering::Relaxed);
```

## `store` for `Atomic<*mut T>`

```rust
pub fn store(&self, ptr: *mut T, order: Ordering)
```

`impl<T> Atomic<*mut T>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

Stores a value into the pointer.

`store` takes an [`Ordering`](../ordering-enum.md) argument which describes the memory ordering
of this operation. Possible values are [`SeqCst`](../ordering-enum.md), [`Release`](../ordering-enum.md) and [`Relaxed`](../ordering-enum.md).

### Panics

Panics if `order` is [`Acquire`](../ordering-enum.md) or [`AcqRel`](../ordering-enum.md).

### Examples

```rust
use std::sync::atomic::{AtomicPtr, Ordering};

let ptr = &mut 5;
let some_ptr = AtomicPtr::new(ptr);

let other_ptr = &mut 10;

some_ptr.store(other_ptr, Ordering::Relaxed);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1852).
