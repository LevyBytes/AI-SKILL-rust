# `improper_ctypes_definitions` lint (warn by default)

The `improper_ctypes_definitions` lint detects incorrect use of
[`extern` function](../../../language/items/functions/extern-function-qualifier.md) definitions.

## Example

```rust
# #![allow(unused)]
pub extern "C" fn str_type(p: &str) { }
```

This will produce:

```text
warning: `extern` fn uses type `str`, which is not FFI-safe
 --> lint_example.rs:3:31
  |
3 | pub extern "C" fn str_type(p: &str) { }
  |                               ^^^^ not FFI-safe
  |
  = help: consider using `*const u8` and a length instead
  = note: string slices have no C equivalent
  = note: `#[warn(improper_ctypes_definitions)]` on by default
```

## Explanation

There are many parameter and return types that may be specified in an
`extern` function that are not compatible with the given ABI. This
lint is an alert that these types should not be used. The lint usually
should provide a description of the issue, along with possibly a hint
on how to resolve it.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#improper-ctypes-definitions).
