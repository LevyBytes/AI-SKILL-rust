# `function_casts_as_integer` lint (warn by default)

The `function_casts_as_integer` lint detects cases where a function item is cast
to an integer.

## Example

```rust
fn foo() {}
let x = foo as usize;
```

This will produce:

```text
warning: direct cast of function item into an integer
 --> lint_example.rs:3:13
  |
3 | let x = foo as usize;
  |             ^^^^^^^^
  |
  = note: `#[warn(function_casts_as_integer)]` on by default
help: first cast to a pointer `as *const ()`
  |
3 | let x = foo as *const () as usize;
  |             ++++++++++++
```

## Explanation

When casting a function item to an integer, it implicitly creates a
function pointer that will in turn be cast to an integer. By making
it explicit, it improves readability of the code and prevents bugs.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#function-casts-as-integer).
