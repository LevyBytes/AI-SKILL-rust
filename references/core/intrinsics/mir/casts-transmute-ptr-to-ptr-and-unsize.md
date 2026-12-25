# MIR casts: `CastTransmute`, `CastPtrToPtr`, `CastUnsize`, `Cast`, `CastKind` and `PointerCoercion`

## `CastTransmute`

```rust
pub fn CastTransmute<T, U>(operand: T) -> U
```

`std::intrinsics::mir::CastTransmute`, also `core::intrinsics::mir::CastTransmute`. Nightly-only: `custom_mir`.

Emits a `CastKind::Transmute` cast.

Needed to test the UB when `sizeof(T) != sizeof(U)`, which can't be
generated via the normal `mem::transmute`.

## `CastPtrToPtr`

```rust
pub fn CastPtrToPtr<T, U>(operand: T) -> U
```

`std::intrinsics::mir::CastPtrToPtr`, also `core::intrinsics::mir::CastPtrToPtr`. Nightly-only: `custom_mir`.

Emits a `CastKind::PtrToPtr` cast.

This allows bypassing normal validation to generate strange casts.

## `CastUnsize`

```rust
pub fn CastUnsize<T, U>(operand: T) -> U
```

`std::intrinsics::mir::CastUnsize`, also `core::intrinsics::mir::CastUnsize`. Nightly-only: `custom_mir`.

Emits a `CastKind::PointerCoercion(Unsize)` cast.

This allows bypassing normal validation to generate strange casts.

## `Cast`

```rust
pub fn Cast<T, U>(operand: T, kind: CastKind) -> U
```

`std::intrinsics::mir::Cast`, also `core::intrinsics::mir::Cast`. Nightly-only: `custom_mir`.

Emits a cast of the specified kind.

## `CastKind` enum

```rust
pub enum CastKind {
    PointerExposeProvenance,
    PointerWithExposedProvenance,
    IntToInt,
    FloatToInt,
    FloatToFloat,
    IntToFloat,
    PtrToPtr,
    FnPtrToPtr,
    Transmute,
    BoxDerefTransmute,
    Subtype,
    PointerCoercion(PointerCoercion),
}
```

`std::intrinsics::mir::CastKind`, also `core::intrinsics::mir::CastKind`. Nightly-only: `custom_mir`.

## `PointerCoercion` enum

```rust
pub enum PointerCoercion {
    ReifyFnPointer(Safety),
    UnsafeFnPointer,
    ClosureFnPointer(Safety),
    MutToConstPointer,
    ArrayToPointer,
    UnsizePointee,
}
```

`std::intrinsics::mir::PointerCoercion`, also `core::intrinsics::mir::PointerCoercion`. Nightly-only: `custom_mir`.

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs#L478).
