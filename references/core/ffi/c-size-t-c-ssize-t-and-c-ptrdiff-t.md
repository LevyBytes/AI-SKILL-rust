# `core::ffi`: `c_size_t`, `c_ssize_t` and `c_ptrdiff_t`

## `c_size_t` type alias

```rust
pub type c_size_t = usize;
```

`std::ffi::c_size_t`, also `core::ffi::c_size_t`. Nightly-only: `c_size_t`.

Equivalent to C's `size_t` type, from `stddef.h` (or `cstddef` for C++).

This type is currently always [`usize`](../primitive-types/integer-types/unsigned-types.md), however in the future there may be
platforms where this is not the case.

## `c_ssize_t` type alias

```rust
pub type c_ssize_t = isize;
```

`std::ffi::c_ssize_t`, also `core::ffi::c_ssize_t`. Nightly-only: `c_size_t`.

Equivalent to C's `ssize_t` (on POSIX) or `SSIZE_T` (on Windows) type.

This type is currently always [`isize`](../primitive-types/integer-types/signed-types.md), however in the future there may be
platforms where this is not the case.

## `c_ptrdiff_t` type alias

```rust
pub type c_ptrdiff_t = isize;
```

`std::ffi::c_ptrdiff_t`, also `core::ffi::c_ptrdiff_t`. Nightly-only: `c_size_t`.

Equivalent to C's `ptrdiff_t` type, from `stddef.h` (or `cstddef` for C++).

This type is currently always [`isize`](../primitive-types/integer-types/signed-types.md), however in the future there may be
platforms where this is not the case.

Source: [`primitives.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/primitives.rs#L161).
