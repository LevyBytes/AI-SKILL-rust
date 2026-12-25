# `unused_macros` lint (warn by default)

The `unused_macros` lint detects macros that were not used.

Note that this lint is distinct from the `unused_macro_rules` lint,
which checks for single rules that never match of an otherwise used
macro, and thus never expand.

## Example

```rust
macro_rules! unused {
    () => {};
}

fn main() {
}
```

This will produce:

```text
warning: unused macro definition: `unused`
 --> lint_example.rs:1:14
  |
1 | macro_rules! unused {
  |              ^^^^^^
  |
  = note: `#[warn(unused_macros)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

Unused macros may signal a mistake or unfinished code. To silence the
warning for the individual macro, prefix the name with an underscore
such as `_my_macro`. If you intended to export the macro to make it
available outside of the crate, use the [`macro_export` attribute](../../../language/macros/path-based-scope.md).

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-macros).
