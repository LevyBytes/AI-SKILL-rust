# `core::profiling`: `compiler_move` and `compiler_copy`

## `profiling` module

Module `core::profiling`. Nightly-only: `profiling_marker_api`.

Profiling markers for compiler instrumentation.

## `compiler_move`

```rust
pub fn compiler_move<T, const SIZE: usize>(_src: *const T, _dst: *mut T)
```

`core::profiling::compiler_move`. Nightly-only: `profiling_marker_api`.

Profiling marker for move operations.

This function is never called at runtime. When `-Z annotate-moves` is enabled,
the compiler creates synthetic debug info that makes move operations appear as
calls to this function in profilers.

The `SIZE` parameter encodes the size of the type being copied. It's the same as
`size_of::<T>()`, and is only present for convenience.

## `compiler_copy`

```rust
pub fn compiler_copy<T, const SIZE: usize>(_src: *const T, _dst: *mut T)
```

`core::profiling::compiler_copy`. Nightly-only: `profiling_marker_api`.

Profiling marker for copy operations.

This function is never called at runtime. When `-Z annotate-moves` is enabled,
the compiler creates synthetic debug info that makes copy operations appear as
calls to this function in profilers.

The `SIZE` parameter encodes the size of the type being copied. It's the same as
`size_of::<T>()`, and is only present for convenience.

Source: [`profiling.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/profiling.rs).
