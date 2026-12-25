# The Rust runtime: the `global_allocator` attribute

## The Rust runtime

r[runtime]

r[runtime.intro]
This section documents features that define some aspects of the Rust runtime.

## The `global_allocator` attribute

r[runtime.global_allocator]

r[runtime.global_allocator.intro]
The *`global_allocator` [attribute](items/generic-parameters/generic-parameters.md)* selects a [memory allocator](../std/alloc/alloc-module.md).

> [!EXAMPLE]
> ```rust
> use core::alloc::{GlobalAlloc, Layout};
> use std::alloc::System;
>
> struct MyAllocator;
>
> unsafe impl GlobalAlloc for MyAllocator {
>     unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
>         unsafe { System.alloc(layout) }
>     }
>     unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
>         unsafe { System.dealloc(ptr, layout) }
>     }
> }
>
> #[global_allocator]
> static GLOBAL: MyAllocator = MyAllocator;
> ```

r[runtime.global_allocator.syntax]
The `global_allocator` attribute uses the [MetaWord](attributes/meta-item-attribute-syntax.md) syntax.

r[runtime.global_allocator.allowed-positions]
The `global_allocator` attribute may only be applied to a [static item](items/static-items/static-items.md) whose type implements the `GlobalAlloc` trait.

r[runtime.global_allocator.duplicates]
The `global_allocator` attribute may only be used once on an item.

r[runtime.global_allocator.single]
The `global_allocator` attribute may only be used once in the crate graph.

r[runtime.global_allocator.stdlib]
The `global_allocator` attribute is exported from the [standard library prelude](../core/prelude/core-prelude-and-editions.md).

Source: [`runtime`](https://doc.rust-lang.org/1.100.1/reference/runtime.html).
