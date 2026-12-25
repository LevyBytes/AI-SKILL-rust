# `Alignment`: `log2`

```rust
pub const fn log2(self) -> u32
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`.

Returns the base-2 logarithm of the alignment.

This is always exact, as `self` represents a power of two.

## Examples

```rust
#![feature(ptr_alignment_type)]
use std::ptr::Alignment;

assert_eq!(Alignment::of::<u8>().log2(), 0);
assert_eq!(Alignment::new(1024).unwrap().log2(), 10);
```

Source: [`alignment.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/alignment.rs#L252).
