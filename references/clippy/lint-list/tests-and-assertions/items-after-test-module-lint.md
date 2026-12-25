# `clippy::items_after_test_module` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.71.0.

Message: An item was found after the testing module `tests`

## What it does

Triggers if an item is declared after the testing module marked with `#[cfg(test)]`.

## Why is this bad?

Having items declared after the testing module is confusing and may lead to bad test coverage.

## Example

```rust,no_run
#[cfg(test)]
mod tests {
    // [...]
}

fn my_function() {
    // [...]
}
```

Use instead:

```rust,no_run
fn my_function() {
    // [...]
}

#[cfg(test)]
mod tests {
    // [...]
}
```

Source: [`items_after_test_module.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/items_after_test_module.rs#L11).
