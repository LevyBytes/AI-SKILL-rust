# `invalid_runtime_symbol_definitions` lint (deny by default)

The `invalid_runtime_symbol_definitions` lint checks the signature of items whose
symbol name is a runtime symbol expected by `core` or `std` differs significantly from the
expected signature (like mismatch ABI, mismatch C variadics, mismatch argument count,
missing return type, ...).

## Example

```rust,compile_fail
#[unsafe(no_mangle)]
pub fn strlen() {} // invalid definition of the `strlen` function
```

This will produce:

```text
error: invalid definition of the runtime `strlen` symbol used by the standard library
 --> lint_example.rs:3:1
  |
3 | pub fn strlen() {} // invalid definition of the `strlen` function
  | ^^^^^^^^^^^^^^^
  |
  = note: expected `unsafe extern "C" fn(*const i8) -> usize` (for the current target)
          found    `fn()`
  = help: either fix the signature or remove any attributes like `#[unsafe(no_mangle)]`, `#[unsafe(export_name = "strlen")]`, or `#[link_name = "strlen"]`
  = note: `#[deny(invalid_runtime_symbol_definitions)]` on by default
```

## Explanation

Up-most care is required when defining runtime symbols assumed and
used by the standard library. They must follow the C specification, not use any
standard-library facility or undefined behavior may occur.

The symbols currently checked are `memcpy`, `memmove`, `memset`, `memcmp`,
`bcmp`, `strlen`, as well as the following POSIX symbols: `open`, `read`, `write`
`close`, `malloc`, `realloc`, `free` and `exit`.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#invalid-runtime-symbol-definitions).
