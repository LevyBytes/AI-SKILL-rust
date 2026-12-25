# Tips for embedded C developers: References vs Pointers

In Rust, pointers (called [_raw pointers_](../../book/advanced-features/unsafe-rust/creating-raw-pointers-in-safe-code.md)) exist but are only used in specific
circumstances, as dereferencing them is always considered `unsafe` -- Rust
cannot provide its usual guarantees about what might be behind the pointer.

In most cases, we instead use _references_, indicated by the `&` symbol, or
_mutable references_, indicated by `&mut`. References behave similarly to
pointers, in that they can be dereferenced to access the underlying values, but
they are a key part of Rust's ownership system: Rust will strictly enforce that
you may only have one mutable reference _or_ multiple non-mutable references to
the same value at any given time.

In practice this means you have to be more careful about whether you need
mutable access to data: where in C the default is mutable and you must be
explicit about `const`, in Rust the opposite is true.

One situation where you might still use raw pointers is interacting directly
with hardware (for example, writing a pointer to a buffer into a DMA peripheral
register), and they are also used under the hood for all peripheral access
crates to allow you to read and write memory-mapped registers.

Source: [`c-tips`](https://doc.rust-lang.org/1.100.1/embedded-book/c-tips/index.html#references-vs-pointers). CC BY-SA 4.0, split and reformatted.
