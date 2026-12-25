# `clippy::zero_sized_map_values` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.50.0.

Message: usage of map with zero-sized value type

## What it does

Checks for maps with zero-sized value types anywhere in the code.

## Why is this bad?

Since there is only a single value for a zero-sized type, a map
containing zero sized values is effectively a set. Using a set in that case improves
readability and communicates intent more clearly.

## Known problems

* A zero-sized type cannot be recovered later if it contains private fields.
* This lints the signature of public items

## Example

```rust,no_run
# use std::collections::HashMap;
fn unique_words(text: &str) -> HashMap<&str, ()> {
    todo!();
}
```

Use instead:

```rust,no_run
# use std::collections::HashSet;
fn unique_words(text: &str) -> HashSet<&str> {
    todo!();
}
```

Source: [`zero_sized_map_values.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/zero_sized_map_values.rs#L10).
