# MIR rvalues: `Checked`, `Offset` and `PtrMetadata`

## `Checked`

```rust
pub fn Checked<T>(binop: T) -> (T, bool)
```

`std::intrinsics::mir::Checked`, also `core::intrinsics::mir::Checked`. Nightly-only: `custom_mir`.

## `Offset`

```rust
pub fn Offset<T, U>(ptr: T, count: U) -> T
```

`std::intrinsics::mir::Offset`, also `core::intrinsics::mir::Offset`. Nightly-only: `custom_mir`.

## `PtrMetadata`

```rust
pub fn PtrMetadata<P: ?Sized>(place: *const P) -> <P as Pointee>::Metadata
```

`std::intrinsics::mir::PtrMetadata`, also `core::intrinsics::mir::PtrMetadata`. Nightly-only: `custom_mir`.

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs#L405).
