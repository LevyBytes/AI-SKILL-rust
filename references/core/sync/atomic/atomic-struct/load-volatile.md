# `AtomicPtr`: volatile read with `load_volatile`

```rust
pub const unsafe fn load_volatile(self: *const Self, order: Ordering) -> *mut T
```

`impl<T> Atomic<*mut T>`. Nightly-only: `atomic_volatile`; const is nightly-only: `atomic_volatile`.

Perform a volatile atomic load from the pointer.

`load_volatile` takes an [`Ordering`](../ordering-enum.md) argument which describes the memory ordering
of this operation. Possible values are [`SeqCst`](../ordering-enum.md), [`Acquire`](../ordering-enum.md) and [`Relaxed`](../ordering-enum.md).

[Volatile reads as externally observable events, with two cases of use](../../../ptr/read-volatile-function.md).

- When a volatile operation is used for memory inside an [allocation](../../../ptr/ptr-module-validity-and-alignment.md), it behaves exactly
  like [`load`](atomic-bool/load-and-store.md#load), except for the additional guarantee that it won't be elided or
  reordered across other externally observable events (see above). This implies that the
  operation will actually access memory and not e.g. be lowered to reusing data from a
  previous load. Other than that, all the usual rules for memory accesses apply (including
  provenance).

- Volatile operations, however, may also be used to access memory that is _outside_ of any Rust
  allocation. In this use-case, the pointer does *not* have to be [valid](../../../ptr/ptr-module-validity-and-alignment.md#safety) for reads. This is
  typically used for CPU and peripheral registers that must be accessed via an I/O memory mapping,
  most commonly at fixed addresses reserved by the hardware. These often have special semantics
  associated to their manipulation, and cannot be used as general purpose memory. Here, any address
  value is possible, including 0 and [`usize::MAX`](../../../primitive-types/integer-types/max.md#max), so long as the semantics of such a read are
  well-defined by the target hardware. The provenance of the pointer is irrelevant, and it can be
  created with [`without_provenance`](../../../ptr/without-provenance.md#without_provenance). The access is allowed to
  trap, which must immediately abort the process. It can also cause other side-effects, but those
  must not affect Rust-allocated memory in any way.

In both cases, the access is also considered atomic with the given `order`. This allows
synchronization with other threads or devices that share memory with this program.

When invoked during const evaluation, this behaves like a regular atomic load. In
particular, such reads must always follow the first of the two cases above.

## Safety

Behavior is undefined if any of the following conditions are violated:

* `self` must be [valid](../../../ptr/ptr-module-validity-and-alignment.md#safety) for reads, or `self` must point to memory
  outside of all Rust allocations and reading from that memory must:
  - not trap, and
  - not cause any memory inside a Rust allocation to be modified.

* `self` must be aligned to `align_of::<AtomicPtr<T>>()` (note that on some platforms this
  can be bigger than `align_of::<*mut T>()`).

* Reading from `self` must produce a properly initialized value of type `*mut T`.

## Panics

Panics if `order` is [`Release`](../ordering-enum.md) or [`AcqRel`](../ordering-enum.md).

## Examples

Assuming an MMIO region at `MMIO_ADDR` that belongs to a device with direct memory
access, we may receive a buffer in shared memory from that device as follows:

```rust,no_run
#![feature(atomic_volatile)]
use std::sync::atomic::{fence, AtomicPtr, Ordering};
use std::ptr;

const MMIO_ADDR: *mut *mut u8 = ptr::without_provenance_mut(0xCAF0);
let atomic_ptr = AtomicPtr::<u8>::from_ptr_raw(MMIO_ADDR);

// Spin until we see a non-zero value.
let buf = 'buf: loop {
    let buf = unsafe { atomic_ptr.load_volatile(Ordering::Relaxed) };
    if !buf.is_null() {
        break 'buf buf;
    }
};
// Synchronize with the store whose value we just read.
// Note: a standard acquire fence may not be sufficient to synchronize with DMA devices.
// Depending on your target, you may have to use inline assembly to emit a special fence.
fence(Ordering::Acquire);

// Now process the data in `buf`.
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1917).
