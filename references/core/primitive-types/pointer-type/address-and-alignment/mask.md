# `pointer`: `mask` on `*const T` and `*mut T`

## `mask` for `*const T`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub fn mask(self, mask: usize) -> *const T
```

`impl<T: PointeeSized> *const T`. Nightly-only: `ptr_mask`.

Masks out bits of the pointer according to a mask.

This is convenience for `ptr.map_addr(|a| a & mask)`.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

### Examples

```rust
#![feature(ptr_mask)]
let v = 17_u32;
let ptr: *const u32 = &v;

// `u32` is 4 bytes aligned,
// which means that lower 2 bits are always 0.
let tag_mask = 0b11;
let ptr_mask = !tag_mask;

// We can store something in these lower bits
let tagged_ptr = ptr.map_addr(|a| a | 0b10);

// Get the "tag" back
let tag = tagged_ptr.addr() & tag_mask;
assert_eq!(tag, 0b10);

// Note that `tagged_ptr` is unaligned, it's UB to read from it.
// To get original pointer `mask` can be used:
let masked_ptr = tagged_ptr.mask(ptr_mask);
assert_eq!(unsafe { *masked_ptr }, 17);
```

## `mask` for `*mut T`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub fn mask(self, mask: usize) -> *mut T
```

`impl<T: PointeeSized> *mut T`. Nightly-only: `ptr_mask`.

Masks out bits of the pointer according to a mask.

This is convenience for `ptr.map_addr(|a| a & mask)`.

For non-`Sized` pointees this operation changes only the data pointer,
leaving the metadata untouched.

### Examples

```rust
#![feature(ptr_mask)]
let mut v = 17_u32;
let ptr: *mut u32 = &mut v;

// `u32` is 4 bytes aligned,
// which means that lower 2 bits are always 0.
let tag_mask = 0b11;
let ptr_mask = !tag_mask;

// We can store something in these lower bits
let tagged_ptr = ptr.map_addr(|a| a | 0b10);

// Get the "tag" back
let tag = tagged_ptr.addr() & tag_mask;
assert_eq!(tag, 0b10);

// Note that `tagged_ptr` is unaligned, it's UB to read from/write to it.
// To get original pointer `mask` can be used:
let masked_ptr = tagged_ptr.mask(ptr_mask);
assert_eq!(unsafe { *masked_ptr }, 17);

unsafe { *masked_ptr = 0 };
assert_eq!(v, 0);
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L529), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
