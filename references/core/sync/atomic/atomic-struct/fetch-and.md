# `AtomicPtr`: changing address bits with `fetch_and`

```rust
pub fn fetch_and(&self, val: usize, order: Ordering) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.91.0.

Performs a bitwise "and" operation on the address of the current
pointer, and the argument `val`, and stores a pointer with provenance of
the current pointer and the resulting address.

This is equivalent to using [`map_addr`](../../../primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md) to atomically perform
`ptr = ptr.map_addr(|a| a & val)`. This can be used in tagged
pointer schemes to atomically unset tag bits.

**Caveat**: This operation returns the previous value. To compute the
stored value without losing provenance, you may use [`map_addr`](../../../primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md). For
example: `a.fetch_and(val).map_addr(|a| a & val)`.

`fetch_and` takes an [`Ordering`](../ordering-enum.md) argument which describes the memory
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
// A tagged pointer
let atom = AtomicPtr::<i64>::new(pointer.map_addr(|a| a | 1));
assert_eq!(atom.fetch_or(1, Ordering::Relaxed).addr() & 1, 1);
// Untag, and extract the previously tagged pointer.
let untagged = atom.fetch_and(!1, Ordering::Relaxed)
    .map_addr(|a| a & !1);
assert_eq!(untagged, pointer);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2663).
