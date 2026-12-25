# Prefetch intrinsics: `prefetch_read_data`, `prefetch_write_data`, `prefetch_read_instruction` and `prefetch_write_instruction`

## `prefetch_read_data`

```rust
pub const fn prefetch_read_data<T, const LOCALITY: i32>(data: *const T)
```

`std::intrinsics::prefetch_read_data`, also `core::intrinsics::prefetch_read_data`. Nightly-only: `core_intrinsics`.

The `prefetch` intrinsic is a hint to the code generator to insert a prefetch instruction
for the given address if supported; otherwise, it is a no-op.
Prefetches have no effect on the behavior of the program but can change its performance
characteristics.

The `LOCALITY` argument is a temporal locality specifier ranging from (0) - no locality,
to (3) - extremely local keep in cache.

This intrinsic does not have a stable counterpart.

## `prefetch_write_data`

```rust
pub const fn prefetch_write_data<T, const LOCALITY: i32>(data: *const T)
```

`std::intrinsics::prefetch_write_data`, also `core::intrinsics::prefetch_write_data`. Nightly-only: `core_intrinsics`.

The `prefetch` intrinsic is a hint to the code generator to insert a prefetch instruction
for the given address if supported; otherwise, it is a no-op.
Prefetches have no effect on the behavior of the program but can change its performance
characteristics.

The `LOCALITY` argument is a temporal locality specifier ranging from (0) - no locality,
to (3) - extremely local keep in cache.

This intrinsic does not have a stable counterpart.

## `prefetch_read_instruction`

```rust
pub const fn prefetch_read_instruction<T, const LOCALITY: i32>(data: *const T)
```

`std::intrinsics::prefetch_read_instruction`, also `core::intrinsics::prefetch_read_instruction`. Nightly-only: `core_intrinsics`.

The `prefetch` intrinsic is a hint to the code generator to insert a prefetch instruction
for the given address if supported; otherwise, it is a no-op.
Prefetches have no effect on the behavior of the program but can change its performance
characteristics.

The `LOCALITY` argument is a temporal locality specifier ranging from (0) - no locality,
to (3) - extremely local keep in cache.

This intrinsic does not have a stable counterpart.

## `prefetch_write_instruction`

```rust
pub const fn prefetch_write_instruction<T, const LOCALITY: i32>(data: *const T)
```

`std::intrinsics::prefetch_write_instruction`, also `core::intrinsics::prefetch_write_instruction`. Nightly-only: `core_intrinsics`.

The `prefetch` intrinsic is a hint to the code generator to insert a prefetch instruction
for the given address if supported; otherwise, it is a no-op.
Prefetches have no effect on the behavior of the program but can change its performance
characteristics.

The `LOCALITY` argument is a temporal locality specifier ranging from (0) - no locality,
to (3) - extremely local keep in cache.

This intrinsic does not have a stable counterpart.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L352).
