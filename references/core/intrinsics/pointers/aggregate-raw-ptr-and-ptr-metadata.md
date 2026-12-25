# Wide pointer intrinsics: `aggregate_raw_ptr` and `ptr_metadata`

## `aggregate_raw_ptr`

```rust
pub const fn aggregate_raw_ptr<P: BuiltinDeref, D, M>(data: D, meta: M) -> P
where
    <P as BuiltinDeref>::Pointee: Pointee<Metadata = M>,
```

`std::intrinsics::aggregate_raw_ptr`, also `core::intrinsics::aggregate_raw_ptr`. Nightly-only: `core_intrinsics`.

Lowers in MIR to `Rvalue::Aggregate` with `AggregateKind::RawPtr`.

This is used to implement functions like `slice::from_raw_parts_mut` and
`ptr::from_raw_parts` in a way compatible with the compiler being able to
change the possible layouts of pointers.

## `ptr_metadata`

```rust
pub const fn ptr_metadata<P: Pointee<Metadata = M> + PointeeSized, M>(ptr: *const P) -> M
```

`std::intrinsics::ptr_metadata`, also `core::intrinsics::ptr_metadata`. Nightly-only: `core_intrinsics`.

Lowers in MIR to `Rvalue::UnaryOp` with `UnOp::PtrMetadata`.

This is used to implement functions like `ptr::metadata`.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3220).
