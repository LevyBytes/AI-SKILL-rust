# `NonNull`: `as_uninit_slice_mut`

```rust
#[must_use]
pub const unsafe fn as_uninit_slice_mut<'a>(self) -> &'a mut [MaybeUninit<T>]
```

`impl<T> NonNull<[T]>`. Nightly-only: `ptr_as_uninit`.

Returns a unique reference to a slice of possibly uninitialized values. In contrast to
[`as_mut`](as-ref-and-as-mut.md#as_mut), this does not require that the value has to be initialized.

For the shared counterpart see [`as_uninit_slice`](as-uninit-slice.md).

## Safety

When calling this method, you have to ensure that all of the following is true:

* The pointer must be [valid](../ptr-module-validity-and-alignment.md#safety) for reads and writes for `ptr.len() * size_of::<T>()`
  many bytes, and it must be properly aligned. This means in particular:

    * The entire memory range of this slice must be contained within a single allocation!
      Slices can never span across multiple allocations.

    * [Alignment is required even for slices of length zero](../../primitive-types/pointer-type/raw-slices-and-arrays/as-uninit-slice.md#safety).

* The total size `ptr.len() * size_of::<T>()` of the slice must be no larger than `isize::MAX`.
  See the safety documentation of [`pointer::offset`](../../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).

* You must enforce Rust's aliasing rules, since the returned lifetime `'a` is
  arbitrarily chosen and does not necessarily reflect the actual lifetime of the data.
  In particular, while this reference exists, the memory the pointer points to must
  not get accessed (read or written) through any other pointer.

This applies even if the result of this method is unused!

See also [`slice::from_raw_parts_mut`](../../slice/from-raw-parts-and-from-raw-parts-mut-functions.md#from_raw_parts_mut).

## Examples

```rust
#![feature(ptr_as_uninit)]

use std::alloc::{Allocator, Layout, Global};
use std::mem::MaybeUninit;
use std::ptr::NonNull;

let memory: NonNull<[u8]> = Global.allocate(Layout::new::<[u8; 32]>())?;
// This is safe as `memory` is valid for reads and writes for `memory.len()` many bytes.
// Note that calling `memory.as_mut()` is not allowed here as the content may be uninitialized.
# #[allow(unused_variables)]
let slice: &mut [MaybeUninit<u8>] = unsafe { memory.as_uninit_slice_mut() };
# // Prevent leaks for Miri.
# unsafe { Global.deallocate(memory.cast(), Layout::new::<[u8; 32]>()); }
# Ok::<_, std::alloc::AllocError>(())
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L1580).
