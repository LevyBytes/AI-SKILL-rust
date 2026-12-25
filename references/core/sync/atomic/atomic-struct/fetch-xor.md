# `AtomicPtr`: changing address bits with `fetch_xor`

```rust
pub fn fetch_xor(&self, val: usize, order: Ordering) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.91.0.

Performs a bitwise "xor" operation on the address of the current
pointer, and the argument `val`, and stores a pointer with provenance of
the current pointer and the resulting address.

This is equivalent to using [`map_addr`](../../../primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md) to atomically perform
`ptr = ptr.map_addr(|a| a ^ val)`. This can be used in tagged
pointer schemes to atomically toggle tag bits.

**Caveat**: This operation returns the previous value. To compute the
stored value without losing provenance, you may use [`map_addr`](../../../primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md). For
example: `a.fetch_xor(val).map_addr(|a| a ^ val)`.

`fetch_xor` takes an [`Ordering`](../ordering-enum.md) argument which describes the memory
ordering of this operation. All ordering modes are possible. Note that
using [`Acquire`](../ordering-enum.md) makes the store part of this operation [`Relaxed`](../ordering-enum.md),
and using [`Release`](../ordering-enum.md) makes the load part [`Relaxed`](../ordering-enum.md).

**Note**: This method is only available on platforms that support atomic
operations on [`AtomicPtr`](../atomic-ptr-alias.md).

This API and its claimed semantics are part of the Strict Provenance
experiment, see the [module documentation for `ptr`](../../../ptr/ptr-module-validity-and-alignment.md) for
details.

## Examples

```rust
use core::sync::atomic::{AtomicPtr, Ordering};

let pointer = &mut 3i64 as *mut i64;
let atom = AtomicPtr::<i64>::new(pointer);

// Toggle a tag bit on the pointer.
atom.fetch_xor(1, Ordering::Relaxed);
assert_eq!(atom.load(Ordering::Relaxed).addr() & 1, 1);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2711).
