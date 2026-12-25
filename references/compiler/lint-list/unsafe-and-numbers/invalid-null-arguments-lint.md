# `invalid_null_arguments` lint (deny by default)

The `invalid_null_arguments` lint checks for invalid usage of null pointers in arguments.

## Example

```rust,compile_fail
# use std::{slice, ptr};
// Undefined behavior
# let _slice: &[u8] =
unsafe { slice::from_raw_parts(ptr::null(), 0) };
```

This will produce:

```text
error: calling this function with a null pointer is undefined behavior, even if the result of the function is unused
 --> lint_example.rs:5:10
  |
5 | unsafe { slice::from_raw_parts(ptr::null(), 0) };
  |          ^^^^^^^^^^^^^^^^^^^^^^-----------^^^^
  |                                |
  |                                null pointer originates from here
  |
  = help: for more information, visit <https://doc.rust-lang.org/std/ptr/index.html> and <https://doc.rust-lang.org/reference/behavior-considered-undefined.html>
  = note: `#[deny(invalid_null_arguments)]` on by default
```

## Explanation

Calling methods whos safety invariants requires non-null ptr with a null pointer
is [Undefined Behavior](../../../language/unsafety/behavior-considered-undefined.md)!

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#invalid-null-arguments).
