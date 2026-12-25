# `std::sync::atomic::fence`: what a fence does, its orderings, panics and an example

## `std::sync::atomic::fence` function

```rust
pub fn fence(order: Ordering)
```

`std::sync::atomic::fence`, also `core::sync::atomic::fence`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

An atomic fence.

Fences create synchronization between themselves and atomic operations or fences in other
threads. It can be helpful to think of a fence as preventing the compiler and CPU from
reordering certain types of memory operations around it, but that is a simplified model which
fails to capture some of the nuances.

There are 3 different ways to use an atomic fence:

- atomic - fence synchronization: an atomic operation with (at least) [`Release`](ordering-enum.md) ordering
  semantics synchronizes with a fence with (at least) [`Acquire`](ordering-enum.md) ordering semantics.
- fence - atomic synchronization: a fence with (at least) [`Release`](ordering-enum.md) ordering semantics
  synchronizes with an atomic operation with (at least) [`Acquire`](ordering-enum.md) ordering semantics.
- fence - fence synchronization: a fence with (at least) [`Release`](ordering-enum.md) ordering semantics
  synchronizes with a fence with (at least) [`Acquire`](ordering-enum.md) ordering semantics.

These 3 ways complement the regular, fence-less, atomic - atomic synchronization.

## Memory Ordering

A fence which has [`SeqCst`](ordering-enum.md) ordering, in addition to having both [`Acquire`](ordering-enum.md) and [`Release`](ordering-enum.md)
semantics, participates in the global program order of the other [`SeqCst`](ordering-enum.md) operations and/or
fences.

Accepts [`Acquire`](ordering-enum.md), [`Release`](ordering-enum.md), [`AcqRel`](ordering-enum.md) and [`SeqCst`](ordering-enum.md) orderings.

## Panics and examples

Panics if `order` is [`Relaxed`](ordering-enum.md).

### Examples

```rust
use std::sync::atomic::AtomicBool;
use std::sync::atomic::fence;
use std::sync::atomic::Ordering;

// A mutual exclusion primitive based on spinlock.
pub struct Mutex {
    flag: AtomicBool,
}

impl Mutex {
    pub fn new() -> Mutex {
        Mutex {
            flag: AtomicBool::new(false),
        }
    }

    pub fn lock(&self) {
        // Wait until the old value is `false`.
        while self
            .flag
            .compare_exchange_weak(false, true, Ordering::Relaxed, Ordering::Relaxed)
            .is_err()
        {}
        // This fence synchronizes-with store in `unlock`.
        fence(Ordering::Acquire);
    }

    pub fn unlock(&self) {
        self.flag.store(false, Ordering::Release);
    }
}
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4814).
