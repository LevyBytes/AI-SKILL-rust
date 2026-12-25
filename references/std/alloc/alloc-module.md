# `std::alloc` module

Module `std::alloc`. Stable since 1.28.0.

Memory allocation APIs.

In a given program, the standard library has one “global” memory allocator
that is used for example by `Box<T>` and `Vec<T>`.

Currently the default global allocator is unspecified. Libraries, however,
like `cdylib`s and `staticlib`s are guaranteed to use the [`System`](system-struct.md) by
default.

## The `#[global_allocator]` attribute

This attribute allows configuring the choice of global allocator.
You can use this to implement a completely custom global allocator
to route all[^system-alloc] default allocation requests to a custom object.

```rust
use std::alloc::{GlobalAlloc, System, Layout};

struct MyAllocator;

unsafe impl GlobalAlloc for MyAllocator {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        unsafe { System.alloc(layout) }
    }

    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
        unsafe { System.dealloc(ptr, layout) }
    }
}

#[global_allocator]
static GLOBAL: MyAllocator = MyAllocator;

fn main() {
    // This `Vec` will allocate memory through `GLOBAL` above
    let mut v = Vec::new();
    v.push(1);
}
```

The attribute is used on a `static` item whose type implements the
[`GlobalAlloc`](../../core/alloc/global-alloc-trait/global-alloc-trait.md) trait. This type can be provided by an external library:

```rust,ignore
use jemallocator::Jemalloc;

#[global_allocator]
static GLOBAL: Jemalloc = Jemalloc;

fn main() {}
```

The `#[global_allocator]` can only be used once in a crate
or its recursive dependencies.

The global allocator is invoked via the functions in this module
([`alloc`](../../alloc/allocation/alloc-function.md), [`alloc_zeroed`](../../alloc/allocation/alloc-zeroed-function.md), [`dealloc`](../../alloc/allocation/dealloc-function.md), [`realloc`](../../alloc/allocation/realloc-function.md)). Note, however,
that invoking those functions is *not* equivalent to directly invoking the underlying methods on
the declared global allocator! See the documentation of those functions for details.

[^system-alloc]: Note that the Rust standard library internals may still
directly call [`System`](system-struct.md) when necessary (for example for the runtime
support typically required to implement a global allocator, see [re-entrance](../../core/alloc/global-alloc-trait/global-alloc-trait.md#re-entrance) on [`GlobalAlloc`](../../core/alloc/global-alloc-trait/global-alloc-trait.md)
for more details).

Source: [`alloc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/alloc.rs).
