# `c_void_returns` lint (warn by default)

The `c_void_returns` lint detects the use of [`core::ffi::c_void`](../../../core/ffi/c-void-enum.md) as a return type.

## Example

```rust
use std::ffi::c_void;

unsafe extern "C" {
    fn foo() -> c_void;
}
```

This will produce:

```text
warning: declarations returning `c_void` are not compatible with C functions returning `void`
 --> lint_example.rs:5:17
  |
5 |     fn foo() -> c_void;
  |             ----^^^^^^
  |             |
  |             help: remove the return type to implicitly return `()`
  |
  = help: returning `()` in Rust is equivalent to returning `void` in C
  = note: `c_void` is only used through raw pointers for compatibility with `void` pointers
  = note: `#[warn(c_void_returns)]` on by default
```

## Explanation

`c_void` is designed for use through a [`pointer`](../../../core/primitive-types/pointer-type/pointer-type.md), equivalent to C's `void*` type. It is a
mistake to use it directly as a return type, and calling `extern` functions declared as such
may result in undefined behavior. C functions that return `void` must be declared to return
[`()`](../../../core/primitive-types/unit-type.md) in Rust (omitting the return type implicitly returns `()`).

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#c-void-returns).
