# `suspicious_runtime_symbol_definitions` lint (warn by default)

The `suspicious_runtime_symbol_definitions` lint checks the signature of items whose
symbol name is a runtime symbol expected by `core` or `std`.

## Example

```rust,no_run,standalone_crate
#[unsafe(no_mangle)]
pub extern "C" fn strlen(ptr: *mut f32) -> usize { 0 }
// suspicious definition of the `strlen` function
// `ptr` should be `*const std::ffi::c_char`
```

This will produce:

```text
warning: suspicious definition of the runtime `strlen` symbol used by the standard library
 --> lint_example.rs:3:1
  |
3 | pub extern "C" fn strlen(ptr: *mut f32) -> usize { 0 }
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: expected `unsafe extern "C" fn(*const i8) -> usize` (for the current target)
          found    `extern "C" fn(*mut f32) -> usize`
  = help: either fix the signature or remove any attributes like `#[unsafe(no_mangle)]`, `#[unsafe(export_name = "strlen")]`, or `#[link_name = "strlen"]`
  = help: allow this lint if the signature is compatible
  = note: `#[warn(suspicious_runtime_symbol_definitions)]` on by default
```

## Explanation

Up-most care is required when defining runtime symbols assumed and
used by the standard library. They must follow the C specification, not use any
standard-library facility or undefined behavior may occur.

The symbols currently checked are `memcpy`, `memmove`, `memset`, `memcmp`,
`bcmp`, `strlen`, as well as the following POSIX symbols: `open`, `read`, `write`
`close`, `malloc`, `realloc`, `free` and `exit`.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#suspicious-runtime-symbol-definitions).
