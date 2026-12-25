# `AtomicPtr`: moving the pointer by bytes with `fetch_byte_add` and `fetch_byte_sub`

## `fetch_byte_add`

```rust
pub fn fetch_byte_add(&self, val: usize, order: Ordering) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.91.0.

Offsets the pointer's address by adding `val` *bytes*, returning the
previous pointer.

This is equivalent to using [`wrapping_byte_add`](../../../primitive-types/pointer-type/arithmetic/wrapping-add-and-wrapping-byte-add-on-const.md#wrapping_byte_add) to atomically
perform `ptr = ptr.wrapping_byte_add(val)`.

`fetch_byte_add` takes an [`Ordering`](../ordering-enum.md) argument which describes the
memory ordering of this operation. All ordering modes are possible. Note
that using [`Acquire`](../ordering-enum.md) makes the store part of this operation
[`Relaxed`](../ordering-enum.md), and using [`Release`](../ordering-enum.md) makes the load part [`Relaxed`](../ordering-enum.md).

**Note**: This method is only available on platforms that support atomic
operations on [`AtomicPtr`](../atomic-ptr-alias.md).

### Examples

```rust
use core::sync::atomic::{AtomicPtr, Ordering};

let atom = AtomicPtr::<i64>::new(core::ptr::null_mut());
assert_eq!(atom.fetch_byte_add(1, Ordering::Relaxed).addr(), 0);
// Note: in units of bytes, not `size_of::<i64>()`.
assert_eq!(atom.load(Ordering::Relaxed).addr(), 1);
```

## `fetch_byte_sub`

```rust
pub fn fetch_byte_sub(&self, val: usize, order: Ordering) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.91.0.

Offsets the pointer's address by subtracting `val` *bytes*, returning the
previous pointer.

This is equivalent to using [`wrapping_byte_sub`](../../../primitive-types/pointer-type/arithmetic/wrapping-sub-and-wrapping-byte-sub-on-const.md#wrapping_byte_sub) to atomically
perform `ptr = ptr.wrapping_byte_sub(val)`.

`fetch_byte_sub` takes an [`Ordering`](../ordering-enum.md) argument which describes the
memory ordering of this operation. All ordering modes are possible. Note
that using [`Acquire`](../ordering-enum.md) makes the store part of this operation
[`Relaxed`](../ordering-enum.md), and using [`Release`](../ordering-enum.md) makes the load part [`Relaxed`](../ordering-enum.md).

**Note**: This method is only available on platforms that support atomic
operations on [`AtomicPtr`](../atomic-ptr-alias.md).

### Examples

```rust
use core::sync::atomic::{AtomicPtr, Ordering};

let mut arr = [0i64, 1];
let atom = AtomicPtr::<i64>::new(&raw mut arr[1]);
assert_eq!(atom.fetch_byte_sub(8, Ordering::Relaxed).addr(), (&raw const arr[1]).addr());
assert_eq!(atom.load(Ordering::Relaxed).addr(), (&raw const arr[0]).addr());
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2526).
