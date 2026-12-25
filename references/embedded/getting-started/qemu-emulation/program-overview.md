# Program overview: `#![no_std]`, `#![no_main]` and `#[entry]`

For convenience here are the most important parts of the source code in `src/main.rs`:

```rust,ignore
#![no_std]
#![no_main]

use panic_halt as _;

use cortex_m_rt::entry;

#[entry]
fn main() -> ! {
    loop {
        // your code goes here
    }
}
```

This program is a bit different from a standard Rust program so let's take a
closer look.

`#![no_std]` indicates that this program will *not* link to the standard crate,
`std`. Instead it will link to its subset: the `core` crate.

`#![no_main]` indicates that this program won't use the standard `main`
interface that most Rust programs use. The main (no pun intended) reason to go
with `no_main` is that using the `main` interface in `no_std` context requires
nightly.

`use panic_halt as _;`. This crate provides a `panic_handler` that defines
the panicking behavior of the program. We will cover this in more detail in the
[Panicking](../panicking.md) chapter of the book.

[`#[entry]`](https://docs.rs/cortex-m-rt-macros/latest/cortex_m_rt_macros/attr.entry.html) is an attribute provided by the [`cortex-m-rt`](https://crates.io/crates/cortex-m-rt) crate that's used
to mark the entry point of the program. As we are not using the standard `main`
interface we need another way to indicate the entry point of the program and
that'd be `#[entry]`.

`fn main() -> !`. Our program will be the *only* process running on the target
hardware so we don't want it to end! We use a [divergent function](../../../by-example/functions/diverging-functions.md) (the `-> !`
bit in the function signature) to ensure at compile time that'll be the case.

Source: [`qemu`](https://doc.rust-lang.org/1.100.1/embedded-book/start/qemu.html#program-overview). CC BY-SA 4.0, split and reformatted.
