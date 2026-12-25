# MIR enum tags: `Discriminant` and `SetDiscriminant`

## `Discriminant`

```rust
pub fn Discriminant<T>(place: T) -> <T as DiscriminantKind>::Discriminant
```

`std::intrinsics::mir::Discriminant`, also `core::intrinsics::mir::Discriminant`. Nightly-only: `custom_mir`.

Gets the discriminant of a place.

## `SetDiscriminant`

```rust
pub fn SetDiscriminant<T>(place: T, index: u32)
```

`std::intrinsics::mir::SetDiscriminant`, also `core::intrinsics::mir::SetDiscriminant`. Nightly-only: `custom_mir`.

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs#L413).
