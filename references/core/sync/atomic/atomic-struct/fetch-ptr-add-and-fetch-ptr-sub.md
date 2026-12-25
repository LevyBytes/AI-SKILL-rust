# `AtomicPtr`: moving the pointer by elements with `fetch_ptr_add` and `fetch_ptr_sub`

## `fetch_ptr_add`

```rust
pub fn fetch_ptr_add(&self, val: usize, order: Ordering) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.91.0.

Offsets the pointer's address by adding `val` (in units of `T`),
returning the previous pointer.

This is equivalent to using [`wrapping_add`](../../../primitive-types/pointer-type/arithmetic/wrapping-add-and-wrapping-byte-add-on-const.md#wrapping_add) to atomically perform the
equivalent of `ptr = ptr.wrapping_add(val);`.

This method operates in units of `T`, which means that it cannot be used
to offset the pointer by an amount which is not a multiple of
`size_of::<T>()`. This can sometimes be inconvenient, as you may want to
work with a deliberately misaligned pointer. In such cases, you may use
the [`fetch_byte_add`](fetch-byte-add-and-fetch-byte-sub.md#fetch_byte_add) method instead.

`fetch_ptr_add` takes an [`Ordering`](../ordering-enum.md) argument which describes the
memory ordering of this operation. All ordering modes are possible. Note
that using [`Acquire`](../ordering-enum.md) makes the store part of this operation
[`Relaxed`](../ordering-enum.md), and using [`Release`](../ordering-enum.md) makes the load part [`Relaxed`](../ordering-enum.md).

**Note**: This method is only available on platforms that support atomic
operations on [`AtomicPtr`](../atomic-ptr-alias.md).

### Examples

```rust
use core::sync::atomic::{AtomicPtr, Ordering};

let atom = AtomicPtr::<i64>::new(core::ptr::null_mut());
assert_eq!(atom.fetch_ptr_add(1, Ordering::Relaxed).addr(), 0);
// Note: units of `size_of::<i64>()`.
assert_eq!(atom.load(Ordering::Relaxed).addr(), 8);
```

## `fetch_ptr_sub`

```rust
pub fn fetch_ptr_sub(&self, val: usize, order: Ordering) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.91.0.

Offsets the pointer's address by subtracting `val` (in units of `T`),
returning the previous pointer.

This is equivalent to using [`wrapping_sub`](../../../primitive-types/pointer-type/arithmetic/wrapping-sub-and-wrapping-byte-sub-on-const.md#wrapping_sub) to atomically perform the
equivalent of `ptr = ptr.wrapping_sub(val);`.

This method operates in units of `T`, which means that it cannot be used
to offset the pointer by an amount which is not a multiple of
`size_of::<T>()`. This can sometimes be inconvenient, as you may want to
work with a deliberately misaligned pointer. In such cases, you may use
the [`fetch_byte_sub`](fetch-byte-add-and-fetch-byte-sub.md#fetch_byte_sub) method instead.

`fetch_ptr_sub` takes an [`Ordering`](../ordering-enum.md) argument which describes the memory
ordering of this operation. All ordering modes are possible. Note that
using [`Acquire`](../ordering-enum.md) makes the store part of this operation [`Relaxed`](../ordering-enum.md),
and using [`Release`](../ordering-enum.md) makes the load part [`Relaxed`](../ordering-enum.md).

**Note**: This method is only available on platforms that support atomic
operations on [`AtomicPtr`](../atomic-ptr-alias.md).

### Examples

```rust
use core::sync::atomic::{AtomicPtr, Ordering};

let array = [1i32, 2i32];
let atom = AtomicPtr::new(array.as_ptr().wrapping_add(1) as *mut _);

assert!(core::ptr::eq(
    atom.fetch_ptr_sub(1, Ordering::Relaxed),
    &array[1],
));
assert!(core::ptr::eq(atom.load(Ordering::Relaxed), &array[0]));
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2446).
