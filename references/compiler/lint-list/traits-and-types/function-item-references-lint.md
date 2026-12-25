# `function_item_references` lint (warn by default)

The `function_item_references` lint detects function references that are
formatted with [`fmt::Pointer`](../../../core/fmt/pointer-trait.md) or transmuted.

## Example

```rust
fn foo() { }

fn main() {
    println!("{:p}", &foo);
}
```

This will produce:

```text
warning: taking a reference to a function item does not give a function pointer
 --> lint_example.rs:4:22
  |
4 |     println!("{:p}", &foo);
  |                      ^^^^ help: cast `foo` to obtain a function pointer: `foo as fn()`
  |
  = note: `#[warn(function_item_references)]` on by default
```

## Explanation

Taking a reference to a function may be mistaken as a way to obtain a
pointer to that function. This can give unexpected results when
formatting the reference as a pointer or transmuting it. This lint is
issued when function references are formatted as pointers, passed as
arguments bound by [`fmt::Pointer`](../../../core/fmt/pointer-trait.md) or transmuted.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#function-item-references).
