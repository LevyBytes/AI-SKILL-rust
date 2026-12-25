# `transmute`: safer alternatives for bytes, pointers and references

## Alternatives

Don't despair: many uses of `transmute` can be achieved through other means.
Below are common applications of `transmute` which can be replaced with safer
constructs.

Turning raw bytes (`[u8; SZ]`) into `u32`, `f64`, etc.:

```rust
# #![allow(unnecessary_transmutes)]
let raw_bytes = [0x78, 0x56, 0x34, 0x12];

let num = unsafe {
    std::mem::transmute::<[u8; 4], u32>(raw_bytes)
};

// use `u32::from_ne_bytes` instead
let num = u32::from_ne_bytes(raw_bytes);
// or use `u32::from_le_bytes` or `u32::from_be_bytes` to specify the endianness
let num = u32::from_le_bytes(raw_bytes);
assert_eq!(num, 0x12345678);
let num = u32::from_be_bytes(raw_bytes);
assert_eq!(num, 0x78563412);
```

Turning a pointer into a `usize`:

```rust,no_run
let ptr = &0;
let ptr_num_transmute = unsafe {
    std::mem::transmute::<&i32, usize>(ptr)
};

// Use an `as` cast instead
let ptr_num_cast = ptr as *const i32 as usize;
```

Note that using `transmute` to turn a pointer to a `usize` is (as noted above) [undefined
behavior](../../../language/unsafety/behavior-considered-undefined.md) in `const` contexts. Also outside of consts, this operation might not behave
as expected -- this is touching on many unspecified aspects of the Rust memory model.
Depending on what the code is doing, the following alternatives are preferable to
pointer-to-integer transmutation:

- If the code just wants to store data of arbitrary type in some buffer and needs to pick a
  type for that buffer, it can use [`MaybeUninit`](../../mem/maybe-uninit-union/maybe-uninit-union.md).
- If the code actually wants to work on the address the pointer points to, it can use `as`
  casts or [`ptr.addr()`](../../primitive-types/pointer-type/address-and-alignment/addr.md).

Turning a `*mut T` into a `&mut T`:

```rust
let ptr: *mut i32 = &mut 0;
let ref_transmuted = unsafe {
    std::mem::transmute::<*mut i32, &mut i32>(ptr)
};

// Use a reborrow instead
let ref_casted = unsafe { &mut *ptr };
```

Turning a `&mut T` into a `&mut U`:

```rust
let ptr = &mut 0;
let val_transmuted = unsafe {
    std::mem::transmute::<&mut i32, &mut u32>(ptr)
};

// Now, put together `as` and reborrowing - note the chaining of `as`
// `as` is not transitive
let val_casts = unsafe { &mut *(ptr as *mut i32 as *mut u32) };
```

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L922).
