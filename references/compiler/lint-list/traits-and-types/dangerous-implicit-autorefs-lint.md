# `dangerous_implicit_autorefs` lint (deny by default)

The `dangerous_implicit_autorefs` lint checks for implicitly taken references
to dereferences of raw pointers.

## Example

```rust,compile_fail
unsafe fn fun(ptr: *mut [u8]) -> *mut [u8] {
    unsafe { &raw mut (*ptr)[..16] }
    //                      ^^^^^^ this calls `IndexMut::index_mut(&mut ..., ..16)`,
    //                             implicitly creating a reference
}
```

This will produce:

```text
error: implicit autoref creates a reference to the dereference of a raw pointer
 --> lint_example.rs:3:23
  |
3 |     unsafe { &raw mut (*ptr)[..16] }
  |                       ^^---^^^^^^^
  |                         |
  |                         this raw pointer has type `*mut [u8]`
  |
  = note: creating a reference requires the pointer target to be valid and imposes aliasing requirements
note: autoref is being applied to this expression, resulting in: `&mut [u8]`
 --> lint_example.rs:3:23
  |
3 |     unsafe { &raw mut (*ptr)[..16] }
  |                       ^^^^^^
  = note: `#[deny(dangerous_implicit_autorefs)]` on by default
help: try using a raw pointer method instead; or if this reference is intentional, make it explicit
  |
3 |     unsafe { &raw mut (&mut (*ptr))[..16] }
  |                       +++++       +
```

## Explanation

When working with raw pointers it's usually undesirable to create references,
since they inflict additional safety requirements. Unfortunately, it's possible
to take a reference to the dereference of a raw pointer implicitly, which inflicts
the usual reference requirements.

If you are sure that you can soundly take a reference, then you can take it explicitly:

```rust
unsafe fn fun(ptr: *mut [u8]) -> *mut [u8] {
    unsafe { &raw mut (&mut *ptr)[..16] }
}
```

Otherwise try to find an alternative way to achieve your goals using only raw pointers:

```rust
use std::ptr;

fn fun(ptr: *mut [u8]) -> *mut [u8] {
    ptr::slice_from_raw_parts_mut(ptr.cast(), 16)
}
```

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#dangerous-implicit-autorefs).
