# `std::mem::type_info::FnPtr` struct

```rust
pub struct FnPtr { /* private fields */ }
```

`std::mem::type_info::FnPtr`, also `core::mem::type_info::FnPtr`. Nightly-only: `type_info`.

Function pointer, e.g. fn(u8),

## `splatted`

```rust
pub const fn splatted(&self) -> Option<u8>
```

`impl FnPtr`. Nightly-only: `type_info`.

Returns the splatted function argument index, or `None` if no argument is splatted.

e.g. in `fn overload(a: u8, #[rustc_splat] b: (f32, usize))` the index is 1,
and it can be called as `overload(a, 1.0, 2)`.

## `is_variadic`

```rust
pub const fn is_variadic(&self) -> bool
```

`impl FnPtr`. Nightly-only: `type_info`.

Whether this function is variadic, e.g. extern "C" fn add(n: usize, mut args: ...);

## `is_unsafe`

```rust
pub const fn is_unsafe(&self) -> bool
```

`impl FnPtr`. Nightly-only: `type_info`.

whether this refers to an unsafe function.

## `abi`

```rust
pub const fn abi(&self) -> Abi
```

`impl FnPtr`. Nightly-only: `type_info`.

Returns the application binary interface. For example extern "C".

## `inputs`

```rust
pub const fn inputs(&self) -> &'static [TypeId]
```

`impl FnPtr`. Nightly-only: `type_info`.

The types of the functions parameters

## `output`

```rust
pub const fn output(&self) -> TypeId
```

`impl FnPtr`. Nightly-only: `type_info`.

List of the types returned by the function. For a function with no output
specified this returns `TypeId::of<()>`.

## Trait implementations

```rust
impl Debug for FnPtr
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L196).
