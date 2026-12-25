# `invalid_macro_export_arguments` lint (deny by default)

The `invalid_macro_export_arguments` lint detects cases where `#[macro_export]` is being used with invalid arguments.

## Example

```rust,compile_fail
#![deny(invalid_macro_export_arguments)]

#[macro_export(invalid_parameter)]
macro_rules! myMacro {
   () => {
        // [...]
   }
}

#[macro_export(too, many, items)]
```

This will produce:

```text
error: valid forms for the attribute are `macro_export` and `macro_export(local_inner_macros)`
 --> lint_example.rs:4:3
  |
4 | #[macro_export(invalid_parameter)]
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #57571 <https://github.com/rust-lang/rust/issues/57571>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(invalid_macro_export_arguments)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

The only valid argument is `#[macro_export(local_inner_macros)]` or no argument (`#[macro_export]`).
You can't have multiple arguments in a `#[macro_export(..)]`, or mention arguments other than `local_inner_macros`.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#invalid-macro-export-arguments).
