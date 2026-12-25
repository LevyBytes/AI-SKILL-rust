# `renamed_and_removed_lints` lint (warn by default)

The `renamed_and_removed_lints` lint detects lints that have been
renamed or removed.

## Example

```rust
#![deny(raw_pointer_derive)]
```

This will produce:

```text
warning: lint `raw_pointer_derive` has been removed: using derive with raw pointers is ok
 --> lint_example.rs:1:9
  |
1 | #![deny(raw_pointer_derive)]
  |         ^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(renamed_and_removed_lints)]` on by default
```

## Explanation

To fix this, either remove the lint or use the new name. This can help
avoid confusion about lints that are no longer valid, and help
maintain consistency for renamed lints.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#renamed-and-removed-lints).
