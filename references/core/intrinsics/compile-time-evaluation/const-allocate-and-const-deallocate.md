# Compile-time heap: `const_allocate`, `const_deallocate` and `const_make_global`

## `const_allocate`

```rust
pub const unsafe fn const_allocate(_size: usize, _align: usize) -> *mut u8
```

`std::intrinsics::const_allocate`, also `core::intrinsics::const_allocate`. Nightly-only: `core_intrinsics`; const is nightly-only: `const_heap`.

Allocates a block of memory at compile time.
At runtime, just returns a null pointer.

### Safety

- The `align` argument must be a power of two.
   - At compile time, a compile error occurs if this constraint is violated.
   - At runtime, it is not checked.

## `const_deallocate`

```rust
pub const unsafe fn const_deallocate(_ptr: *mut u8, _size: usize, _align: usize)
```

`std::intrinsics::const_deallocate`, also `core::intrinsics::const_deallocate`. Nightly-only: `core_intrinsics`; const is nightly-only: `const_heap`.

Deallocates a memory which allocated by `intrinsics::const_allocate` at compile time.
At runtime, it does nothing.

### Safety

- The `align` argument must be a power of two.
   - At compile time, a compile error occurs if this constraint is violated.
   - At runtime, it is not checked.
- If the `ptr` is created in an another const, this intrinsic doesn't deallocate it.
- If the `ptr` is pointing to a local variable, this intrinsic doesn't deallocate it.

## `const_make_global`

```rust
pub const unsafe fn const_make_global(ptr: *mut u8) -> *const u8
```

`std::intrinsics::const_make_global`, also `core::intrinsics::const_make_global`. Nightly-only: `core_intrinsics`; const is nightly-only: `const_heap`.

Convert the allocation this pointer points to into immutable global memory.
The pointer must point to the beginning of a heap allocation.
This operation only makes sense during compile time. At runtime, it does nothing.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2750).
