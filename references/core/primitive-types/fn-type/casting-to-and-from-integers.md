# Primitive type `fn`: casting to and from integers

## Casting to and from integers

You can cast function pointers directly to integers:

```rust
let fnptr: fn(i32) -> i32 = |x| x+2;
let fnptr_addr = fnptr as usize;
```

However, a direct cast back is not possible. You need to use `transmute`:

```rust
# #[cfg(not(miri))] { // disabled because it fails with -Zmiri-strict-provenance
# let fnptr: fn(i32) -> i32 = |x| x+2;
# let fnptr_addr = fnptr as usize;
let fnptr = fnptr_addr as *const ();
let fnptr: fn(i32) -> i32 = unsafe { std::mem::transmute(fnptr) };
assert_eq!(fnptr(40), 42);
# }
```

Crucially, we `as`-cast to a raw pointer before `transmute`ing to a function pointer.
This avoids an integer-to-pointer `transmute`, which can be problematic.
Transmuting between raw pointers and function pointers (i.e., two pointer types) is fine.

Note that all of this is not portable to platforms where function pointers and data pointers
have different sizes.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1921).
