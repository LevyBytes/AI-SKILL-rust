# `duplicate_tools` lint (deny by default)

The `duplicate_tools` lint detects duplicate tools found in crate-level
[`register_tool` attributes](../../../unstable-features/language-features/macros-and-attributes/register-tool-feature.md) (including `register_attribute_tool` or `register_lint_tool`).

## Example

```rust,compile_fail
#![feature(register_tool)]
#![register_tool(foo)]
#![register_tool(foo)]
```

This will produce:

```text
error: duplicate tool `foo` registered
 --> lint_example.rs:3:18
  |
2 | #![register_tool(foo)]
  |                  --- already registered here
3 | #![register_tool(foo)]
  |                  ^^^
  |
  = note: `#[deny(duplicate_tools)]` on by default
```

## Explanation

Enabling a tool more than once is a no-op.
To avoid this warning, remove the second `register_tool()` attribute.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#duplicate-tools).
