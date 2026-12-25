# `std::alloc::System` struct

```rust
pub struct System;
```

`std::alloc::System`. Stable since 1.28.0.

The default memory allocator provided by the operating system.

This is based on `malloc` on Unix platforms and `HeapAlloc` on Windows,
plus related functions. However, it is not valid to mix use of the backing
system allocator with `System`, as this implementation may include extra
work, such as to serve alignment requests greater than the alignment
provided directly by the backing system allocator.

This type implements the [`GlobalAlloc`](../../core/alloc/global-alloc-trait/global-alloc-trait.md) trait. Currently the default
global allocator is unspecified. Libraries, however, like `cdylib`s and
`staticlib`s are guaranteed to use the `System` by default and as such
work as if they had this definition:

```rust
use std::alloc::System;

#[global_allocator]
static A: System = System;

fn main() {
    let a = Box::new(4); // Allocates from the system allocator.
    println!("{a}");
}
```

Note that this does *not* mean you can deallocate allocations from [`Global`](../../alloc/allocation/global-allocator-wrapper.md)
with `System` (or vice-versa), as the [`Global`](../../alloc/allocation/global-allocator-wrapper.md) allocator is special in
the compiler. For more details, see the relevant docs about
[`#[global_allocator]`](../../core/alloc/global-alloc-trait/the-global-allocator-attribute.md#the-global_allocator-attribute).

You can also define your own wrapper around `System` if you'd like, such as
keeping track of the number of all bytes allocated (note that due to
optimizations, this may not be accurate):

```rust
use std::alloc::{System, GlobalAlloc, Layout};
use std::sync::atomic::{AtomicUsize, Ordering::Relaxed};

struct Counter;

static ALLOCATED: AtomicUsize = AtomicUsize::new(0);

unsafe impl GlobalAlloc for Counter {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        let ret = unsafe { System.alloc(layout) };
        if !ret.is_null() {
            ALLOCATED.fetch_add(layout.size(), Relaxed);
        }
        ret
    }

    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
        unsafe { System.dealloc(ptr, layout); }
        ALLOCATED.fetch_sub(layout.size(), Relaxed);
    }
}

#[global_allocator]
static A: Counter = Counter;

fn main() {
    println!("allocated bytes before main: {}", ALLOCATED.load(Relaxed));
}
```

It can also be used directly to allocate memory independently of whatever
global allocator has been selected for a Rust program. For example if a Rust
program opts in to using jemalloc as the global allocator, `System` will
still allocate memory using `malloc` and `HeapAlloc`.

## Trait implementations

```rust
impl Clone for System
impl Default for System
impl Copy for System
impl Debug for System
impl AllocatorClone for System
impl StaticAllocator for System
impl Allocator for System
impl GlobalAllocator for System
```

Source: [`alloc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/alloc.rs#L154).
