# Primitive type `fn`: safe and unsafe function pointers

Primitive type `fn`.

Stable since 1.0.0.

Function pointers, like `fn(usize) -> bool`.

*See also the traits [`Fn`](../../ops/closure-traits/fn-trait.md), [`FnMut`](../../ops/closure-traits/fn-mut-trait.md), and [`FnOnce`](../../ops/closure-traits/fn-once-trait.md).*

Function pointers are pointers that point to *code*, not data. They can be called
just like functions. Like references, function pointers are, among other things, assumed to
not be null, so if you want to pass a function pointer over FFI and be able to accommodate null
pointers, make your type [`Option<fn()>`](../../option/nullable-pointers.md#options-and-pointers-nullable-pointers)
with your required signature.

Note that FFI requires additional care to ensure that the ABI for both sides of the call match.
The exact requirements are not currently documented.

## Safety

Plain function pointers are obtained by casting either plain functions, or closures that don't
capture an environment:

```rust
fn add_one(x: usize) -> usize {
    x + 1
}

let ptr: fn(usize) -> usize = add_one;
assert_eq!(ptr(5), 6);

let clos: fn(usize) -> usize = |x| x + 5;
assert_eq!(clos(5), 10);
```

In addition to varying based on their signature, function pointers come in two flavors: safe
and unsafe. Plain `fn()` function pointers can only point to safe functions,
while `unsafe fn()` function pointers can point to safe or unsafe functions.

```rust
fn add_one(x: usize) -> usize {
    x + 1
}

unsafe fn add_one_unsafely(x: usize) -> usize {
    x + 1
}

let safe_ptr: fn(usize) -> usize = add_one;

//ERROR: mismatched types: expected normal fn, found unsafe fn
//let bad_ptr: fn(usize) -> usize = add_one_unsafely;

let unsafe_ptr: unsafe fn(usize) -> usize = add_one_unsafely;
let really_safe_ptr: unsafe fn(usize) -> usize = add_one;
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1921).
