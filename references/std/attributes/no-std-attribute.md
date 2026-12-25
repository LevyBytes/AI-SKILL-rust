# Attribute `no_std`

Prevents automatically linking the standard library.

Written as an inner attribute at the top of the crate root, the `no_std` attribute stops
the compiler from linking [`std`](../std-crate-and-what-its-documentation-contains.md) into the crate, and only links [`core`](../../core/core-crate.md).

The attribute also swaps which prelude gets inserted, with the [`core`](../../core/core-crate.md) prelude replacing
the [`std`](../std-crate-and-what-its-documentation-contains.md) prelude. Items like [`Option`](../../core/option/option-enum/option-enum.md), [`Result`](../../core/result/result-enum/result-enum.md), and the primitive types remain
available from [`core`](../../core/core-crate.md) without any imports needed:

```rust,ignore
#![no_std]

fn halve(x: u32) -> Option<u32> {
    if x % 2 == 0 { Some(x / 2) } else { None }
}
```

Anything that requires heap memory allocations is not part of [`core`](../../core/core-crate.md). Linking the [`alloc`](../../alloc/alloc-crate.md)
crate explicitly can be used to include these types:

```rust,ignore
#![no_std]

extern crate alloc;

use alloc::vec::Vec;
```

A `no_std` binary also removes the startup routine and default panic handler `std`
normally provides. It must define its own `#[panic_handler]`, and typically its own
entry point by additionally using `#![no_main]`:

```rust,ignore
#![no_std]
#![no_main]

use core::panic::PanicInfo;

#[panic_handler]
fn on_panic(_info: &PanicInfo) -> ! {
    loop {}
}
```

For more information, see the Reference on [the `no_std` attribute](../../language/names/preludes/extern-prelude-and-no-std.md#the-no_std-attribute).

Source: [`attribute_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/attribute_docs.rs#L353).
