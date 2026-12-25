# `[MaybeUninit<T>]`: `align_to_uninit_mut`

```rust
#[must_use]
pub fn align_to_uninit_mut<U>(&mut self) -> (&mut Self, &mut [MaybeUninit<U>], &mut Self)
```

`impl<T> [MaybeUninit<T>]`. Nightly-only: `align_to_uninit_mut`.

Transmutes the mutable uninitialized slice to a mutable uninitialized slice of
another type, ensuring alignment of the types is maintained.

This is a safe wrapper around [`slice::align_to_mut`](../views-and-pointers/align-to-and-align-to-mut.md#align_to_mut), so inherits the same
guarantees as that method.

## Examples

```rust
#![feature(align_to_uninit_mut)]
use std::mem::MaybeUninit;

pub struct BumpAllocator<'scope> {
    memory: &'scope mut [MaybeUninit<u8>],
}

impl<'scope> BumpAllocator<'scope> {
    pub fn new(memory: &'scope mut [MaybeUninit<u8>]) -> Self {
        Self { memory }
    }
    pub fn try_alloc_uninit<T>(&mut self) -> Option<&'scope mut MaybeUninit<T>> {
        let first_end = self.memory.as_ptr().align_offset(align_of::<T>()) + size_of::<T>();
        let prefix = self.memory.split_off_mut(..first_end)?;
        Some(&mut prefix.align_to_uninit_mut::<T>().1[0])
    }
    pub fn try_alloc_u32(&mut self, value: u32) -> Option<&'scope mut u32> {
        let uninit = self.try_alloc_uninit()?;
        Some(uninit.write(value))
    }
}

let mut memory = [MaybeUninit::<u8>::uninit(); 10];
let mut allocator = BumpAllocator::new(&mut memory);
let v = allocator.try_alloc_u32(42);
assert_eq!(v, Some(&mut 42));
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L5421).
