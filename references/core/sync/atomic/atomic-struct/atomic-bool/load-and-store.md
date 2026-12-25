# `AtomicBool`: reading and writing with `load` and `store`

## `load`

```rust
pub fn load(&self, order: Ordering) -> bool
```

`impl Atomic<bool>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

Loads a value from the bool.

`load` takes an [`Ordering`](../../ordering-enum.md) argument which describes the memory ordering
of this operation. Possible values are [`SeqCst`](../../ordering-enum.md), [`Acquire`](../../ordering-enum.md) and [`Relaxed`](../../ordering-enum.md).

### Panics

Panics if `order` is [`Release`](../../ordering-enum.md) or [`AcqRel`](../../ordering-enum.md).

### Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let some_bool = AtomicBool::new(true);

assert_eq!(some_bool.load(Ordering::Relaxed), true);
```

## `store`

```rust
pub fn store(&self, val: bool, order: Ordering)
```

`impl Atomic<bool>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

Stores a value into the bool.

`store` takes an [`Ordering`](../../ordering-enum.md) argument which describes the memory ordering
of this operation. Possible values are [`SeqCst`](../../ordering-enum.md), [`Release`](../../ordering-enum.md) and [`Relaxed`](../../ordering-enum.md).

### Panics

Panics if `order` is [`Acquire`](../../ordering-enum.md) or [`AcqRel`](../../ordering-enum.md).

### Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let some_bool = AtomicBool::new(true);

some_bool.store(false, Ordering::Relaxed);
assert_eq!(some_bool.load(Ordering::Relaxed), false);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L769).
