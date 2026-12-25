# `TypeId`: `size`

```rust
pub const fn size(self) -> Option<usize>
```

`impl TypeId`. Nightly-only: `type_info`.

Returns the size of the type represented by this `TypeId`. `None` if it is unsized.

## Examples

```rust
#![feature(type_info)]
use std::any::TypeId;

assert_eq!(const { TypeId::of::<u32>().size() }, Some(4));
assert_eq!(const { TypeId::of::<[u8; 16]>().size() }, Some(16));
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L330).
