# `core::intrinsics::mir::BasicBlock` enum

```rust
pub enum BasicBlock {
    Normal,
    Cleanup,
}
```

`std::intrinsics::mir::BasicBlock`, also `core::intrinsics::mir::BasicBlock`. Nightly-only: `custom_mir`.

Type representing basic blocks.

All terminators will have this type as a return type. It helps achieve some type safety.

## Variants

- **`Normal`**: A non-cleanup basic block.
- **`Cleanup`**: A basic block that lies on an unwind path.

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs#L300).
