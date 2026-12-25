# `AtomicPtr`: volatile write with `store_volatile`

```rust
pub const unsafe fn store_volatile(self: *const Self, ptr: *mut T, order: Ordering)
```

`impl<T> Atomic<*mut T>`. Nightly-only: `atomic_volatile`; const is nightly-only: `atomic_volatile`.

Performs a volatile atomic store into the pointer.

`store_volatile` takes an [`Ordering`](../ordering-enum.md) argument which describes the memory ordering
of this operation. Possible values are [`SeqCst`](../ordering-enum.md), [`Release`](../ordering-enum.md) and [`Relaxed`](../ordering-enum.md).

[Volatile writes as externally observable events, with two cases of use](../../../ptr/write-volatile-function.md).

- When a volatile operation is used for memory inside an [allocation](../../../ptr/ptr-module-validity-and-alignment.md), it behaves exactly like
  [`store`](atomic-bool/load-and-store.md#store), except for the additional guarantee that it won't be elided or reordered
  across other externally observable events (see above). This implies that the operation will
  actually access memory and not e.g. be lowered to a register access. Other than that, all the
  usual rules for memory accesses apply (including provenance).

- Volatile operations, however, may also be used to access memory that is _outside_ of any Rust
  allocation. In this use-case, the pointer does *not* have to be [valid](../../../ptr/ptr-module-validity-and-alignment.md#safety) for writes. This is
  typically used for CPU and peripheral registers that must be accessed via an I/O memory mapping,
  most commonly at fixed addresses reserved by the hardware. These often have special semantics
  associated to their manipulation, and cannot be used as general purpose memory. Here, any address
  value is possible, including 0 and [`usize::MAX`](../../../primitive-types/integer-types/max.md#max), so long as the semantics of such a write are
  well-defined by the target hardware. The provenance of the pointer is irrelevant, and it can be
  created with [`without_provenance_mut`](../../../ptr/without-provenance.md#without_provenance_mut). The access is allowed
  to trap, which must immediately abort the process. It can also cause other side-effects, but those
  must not affect Rust-allocated memory in any way.

[The volatile access is atomic with the given `order` in both cases](load-volatile.md).

When invoked during const evaluation, this behaves like a regular atomic store. In
particular, such reads must always follow the first of the two cases above.

## Safety

Behavior is undefined if any of the following conditions are violated:

* `self` must be either [valid](../../../ptr/ptr-module-validity-and-alignment.md#safety) for writes, or `self` must point to memory
  outside of all Rust allocations and writing to that memory must:
  - not trap, and
  - not cause any memory inside a Rust allocation to be modified.

* `self` must be aligned to `align_of::<AtomicPtr<T>>()` (note that on some platforms this
  can be bigger than `align_of::<*mut T>()`).

## Panics

Panics if `order` is [`Acquire`](../ordering-enum.md) or [`AcqRel`](../ordering-enum.md).

## Examples

Assuming an MMIO region at `MMIO_ADDR` that belongs to a device with direct memory
access, we may submit a buffer in shared memory to that device as follows:

```rust,no_run
#![feature(atomic_volatile)]
use std::sync::atomic::{fence, AtomicPtr, Ordering};
use std::ptr;

const MMIO_ADDR: *mut *mut u8 = ptr::without_provenance_mut(0xCAF0);
let atomic_ptr = AtomicPtr::<u8>::from_ptr_raw(MMIO_ADDR);

// Prepare some data for the DMA device.
# fn get_dma_buffer() -> *mut u8 { panic!() }
let buf = get_dma_buffer();

// Ensure the other side can synchronize with the store we do below.
// Note: a standard release fence may not be sufficient to synchronize with DMA devices.
// Depending on your target, you may have to use inline assembly to emit a special fence.
fence(Ordering::Release);

unsafe { atomic_ptr.store_volatile(buf, Ordering::Relaxed) };
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2011).
