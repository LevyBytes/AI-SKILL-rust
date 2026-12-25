# MIR statements: `StorageLive`, `StorageDead` and `Assume`

## `StorageLive`

```rust
pub fn StorageLive<T>(local: T)
```

`std::intrinsics::mir::StorageLive`, also `core::intrinsics::mir::StorageLive`. Nightly-only: `custom_mir`.

## `StorageDead`

```rust
pub fn StorageDead<T>(local: T)
```

`std::intrinsics::mir::StorageDead`, also `core::intrinsics::mir::StorageDead`. Nightly-only: `custom_mir`.

## `Assume`

```rust
pub fn Assume(operand: bool)
```

`std::intrinsics::mir::Assume`, also `core::intrinsics::mir::Assume`. Nightly-only: `custom_mir`.

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs#L402).
