# `clippy::redundant_test_prefix` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.88.0.

Message: redundant `test_` prefix in test function name

## What it does

Checks for test functions (functions annotated with `#[test]`) that are prefixed
with `test_` which is redundant.

## Why is this bad?

This is redundant because test functions are already annotated with `#[test]`.
Moreover, it clutters the output of `cargo test` since test functions are expanded as
`module::tests::test_use_case` in the output. Without the redundant prefix, the output
becomes `module::tests::use_case`, which is more readable.

## Example

```rust,no_run
#[cfg(test)]
mod tests {
  use super::*;

  #[test]
  fn test_use_case() {
      // test code
  }
}
```

Use instead:

```rust,no_run
#[cfg(test)]
mod tests {
  use super::*;

  #[test]
  fn use_case() {
      // test code
  }
}
```

## Note

Clippy can only lint compiled code. For this lint to trigger, you must configure `cargo clippy`
to include test compilation, for instance, by using flags such as `--tests` or `--all-targets`.

Source: [`redundant_test_prefix.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_test_prefix.rs#L14).
