# `ffi_unwind_calls` lint (allowed by default)

The `ffi_unwind_calls` lint detects calls to foreign functions or function pointers with
`C-unwind` or other FFI-unwind ABIs.

## Example

```rust
#![warn(ffi_unwind_calls)]

unsafe extern "C-unwind" {
    fn foo();
}

fn bar() {
    unsafe { foo(); }
    let ptr: unsafe extern "C-unwind" fn() = foo;
    unsafe { ptr(); }
}
```

This will produce:

```text
warning: call to foreign function with FFI-unwind ABI
 --> lint_example.rs:9:14
  |
9 |     unsafe { foo(); }
  |              ^^^^^ call to foreign function with FFI-unwind ABI
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![warn(ffi_unwind_calls)]
  |         ^^^^^^^^^^^^^^^^


warning: call to function pointer with FFI-unwind ABI
  --> lint_example.rs:11:14
   |
11 |     unsafe { ptr(); }
   |              ^^^^^ call to function pointer with FFI-unwind ABI
```

## Explanation

For crates containing such calls, if they are compiled with `-C panic=unwind` then the
produced library cannot be linked with crates compiled with `-C panic=abort`. For crates
that desire this ability it is therefore necessary to avoid such calls.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#ffi-unwind-calls).
