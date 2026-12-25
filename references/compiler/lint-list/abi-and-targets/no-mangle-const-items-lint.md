# `no_mangle_const_items` lint (deny by default)

The `no_mangle_const_items` lint detects any `const` items with the
[`no_mangle` attribute](../../../language/application-binary-interface/the-no-mangle-attribute.md).

## Example

```rust,compile_fail,edition2021
#[no_mangle]
const FOO: i32 = 5;
```

This will produce:

```text
error: const items should never be `#[no_mangle]`
 --> lint_example.rs:3:1
  |
3 | const FOO: i32 = 5;
  | ------^^^^^^^^^^^^^
  | |
  | help: try a static value: `pub static`
  |
  = note: `#[deny(no_mangle_const_items)]` on by default
```

## Explanation

Constants do not have their symbols exported, and therefore, this
probably means you meant to use a [`static`](../../../language/items/static-items/static-items.md), not a [`const`](../../../language/items/constant-items/constant-items.md).

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#no-mangle-const-items).
