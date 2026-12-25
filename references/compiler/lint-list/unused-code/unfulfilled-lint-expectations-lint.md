# `unfulfilled_lint_expectations` lint (warn by default)

The `unfulfilled_lint_expectations` lint detects when a lint expectation is
unfulfilled.

## Example

```rust
#[expect(unused_variables)]
let x = 10;
println!("{}", x);
```

This will produce:

```text
warning: this lint expectation is unfulfilled
 --> lint_example.rs:2:10
  |
2 | #[expect(unused_variables)]
  |          ^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(unfulfilled_lint_expectations)]` on by default
```

## Explanation

The `#[expect]` attribute can be used to create a lint expectation. The
expectation is fulfilled, if a `#[warn]` attribute at the same location
would result in a lint emission. If the expectation is unfulfilled,
because no lint was emitted, this lint will be emitted on the attribute.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unfulfilled-lint-expectations).
