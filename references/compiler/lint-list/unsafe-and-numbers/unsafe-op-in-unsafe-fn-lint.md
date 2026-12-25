# `unsafe_op_in_unsafe_fn` lint (allowed by default)

The `unsafe_op_in_unsafe_fn` lint detects unsafe operations in unsafe
functions without an explicit unsafe block.

## Example

```rust,compile_fail
#![deny(unsafe_op_in_unsafe_fn)]

unsafe fn foo() {}

unsafe fn bar() {
    foo();
}

fn main() {}
```

This will produce:

```text
error[E0133]: call to unsafe function `foo` is unsafe and requires unsafe block
 --> lint_example.rs:6:5
  |
6 |     foo();
  |     ^^^^^ call to unsafe function
  |
  = note: consult the function's documentation for information on how to avoid undefined behavior
note: an unsafe function restricts its caller, but its body is safe by default
 --> lint_example.rs:5:1
  |
5 | unsafe fn bar() {
  | ^^^^^^^^^^^^^^^
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/unsafe-op-in-unsafe-fn.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(unsafe_op_in_unsafe_fn)]
  |         ^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

Currently, an [`unsafe fn`](../../../language/unsafety/the-unsafe-keyword.md) allows any [unsafe](../../../language/unsafety/unsafe-operations.md) operation within its
body. However, this can increase the surface area of code that needs
to be scrutinized for proper behavior. The [`unsafe` block](../../../language/statements-and-expressions/expressions/block-expressions/unsafe-blocks.md#unsafe-blocks) provides a
convenient way to make it clear exactly which parts of the code are
performing unsafe operations. In the future, it is desired to change
it so that unsafe operations cannot be performed in an `unsafe fn`
without an `unsafe` block.

The fix to this is to wrap the unsafe code in an `unsafe` block.

This lint is "allow" by default on editions up to 2021, from 2024 it is
"warn" by default; the plan for increasing severity further is
still being considered. See [RFC #2585](https://rust-lang.github.io/rfcs/2585-unsafe-block-in-unsafe-fn.html) and [issue #71668](https://github.com/rust-lang/rust/issues/71668) for more
details.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unsafe-op-in-unsafe-fn).
