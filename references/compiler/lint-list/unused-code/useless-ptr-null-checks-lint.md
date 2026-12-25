# `useless_ptr_null_checks` lint (warn by default)

The `useless_ptr_null_checks` lint checks for useless null checks against pointers
obtained from non-null types.

## Example

```rust
# fn test() {}
let fn_ptr: fn() = /* somehow obtained nullable function pointer */
#   test;

if (fn_ptr as *const ()).is_null() { /* ... */ }
```

This will produce:

```text
warning: function pointers are not nullable, so checking them for null will always return false
 --> lint_example.rs:6:4
  |
6 | if (fn_ptr as *const ()).is_null() { /* ... */ }
  |    ^------^^^^^^^^^^^^^^^^^^^^^^^^
  |     |
  |     expression has type `fn()`
  |
  = help: wrap the function pointer inside an `Option` and use `Option::is_none` to check for null pointer value
  = note: `#[warn(useless_ptr_null_checks)]` on by default
```

## Explanation

Function pointers and references are assumed to be non-null, checking them for null
will always return false.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#useless-ptr-null-checks).
