# `Alignment`: `MIN` and `Default`

## `MIN`

```rust
pub const MIN: Self
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`.

The smallest possible alignment, 1.

All addresses are always aligned at least this much.

### Examples

```rust
#![feature(ptr_alignment_type)]
use std::mem::Alignment;

assert_eq!(Alignment::MIN.as_usize(), 1);
```

## `Default` for `Alignment`

```rust
impl Default for Alignment
```

Nightly-only: `ptr_alignment_type`; const is nightly-only: `const_default`.

Returns [`Alignment::MIN`](#min), which is valid for any type.

Source: [`alignment.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/alignment.rs#L46).
