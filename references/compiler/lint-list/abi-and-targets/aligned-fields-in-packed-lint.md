# `aligned_fields_in_packed` lint (deny by default)

The `aligned_fields_in_packed` lint detects fields with `align` representation hints
inside `repr(C)` types with `packed` representation hint.

## Example

```rust,compile_fail
#[repr(C, align(16))]
struct Aligned(i32);

#[repr(C, packed)] // error!
struct Packed(Aligned);
```

This will produce:

```text
error: packed type cannot transitively contain a `#[repr(align)]` type
 --> lint_example.rs:6:1
  |
6 | struct Packed(Aligned);
  | ^^^^^^^^^^^^^
  |
note: `Aligned` has a `#[repr(align)]` attribute
 --> lint_example.rs:3:1
  |
3 | struct Aligned(i32);
  | ^^^^^^^^^^^^^^
  = note: `#[deny(aligned_fields_in_packed)]` on by default
```

## Explanation

The behavior of this combination of hints is inconsistent across C compilers. The layout
computed for these types by Rust may thus not match the layout actually used by C.
Specifically, Rust always follows the GCC convention, which makes it incompatible with MSVC
for these types. This may change in the future for targets where GCC is not the default C
compiler.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#aligned-fields-in-packed).
