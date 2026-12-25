# `missing_abi` lint (warn by default)

The `missing_abi` lint detects cases where the ABI is omitted from
`extern` declarations.

## Example

```rust,compile_fail
#![deny(missing_abi)]

extern fn foo() {}
```

This will produce:

```text
error: `extern` declarations without an explicit ABI are deprecated
 --> lint_example.rs:4:1
  |
4 | extern fn foo() {}
  | ^^^^^^ help: explicitly specify the "C" ABI: `extern "C"`
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(missing_abi)]
  |         ^^^^^^^^^^^
```

## Explanation

For historic reasons, Rust implicitly selects `C` as the default ABI for
`extern` declarations. [Other ABIs](../../../language/items/external-blocks/standard-abi-strings.md) like `C-unwind` and `system` have
been added since then, and especially with their addition seeing the ABI
easily makes code review easier.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#missing-abi).
