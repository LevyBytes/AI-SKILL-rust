# `std::mem::copy` function

```rust
pub const fn copy<T: Copy>(x: &T) -> T
```

`std::mem::copy`, also `core::mem::copy`. Nightly-only: `mem_copy_fn`.

Bitwise-copies a value.

This function is not magic; it is literally defined as

```rust
pub const fn copy<T: Copy>(x: &T) -> T { *x }
```

It is useful when you want to pass a function pointer to a combinator, rather than defining a new closure.

Example:

```rust
#![feature(mem_copy_fn)]
use core::mem::copy;
let result_from_ffi_function: Result<(), &i32> = Err(&1);
let result_copied: Result<(), i32> = result_from_ffi_function.map_err(copy);
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L1071).
