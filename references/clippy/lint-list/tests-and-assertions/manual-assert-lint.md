# `clippy::manual_assert` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.57.0.

Message: `panic!` and only a `panic!` in `if`-then statement

## What it does

Detects `if`-then-`panic!` that can be replaced with `assert!`.

## Why is this bad?

`assert!` is simpler than `if`-then-`panic!`.

## Example

```rust,no_run
let sad_people: Vec<&str> = vec![];
if !sad_people.is_empty() {
    panic!("there are sad people: {:?}", sad_people);
}
```

Use instead:

```rust,no_run
let sad_people: Vec<&str> = vec![];
assert!(sad_people.is_empty(), "there are sad people: {:?}", sad_people);
```

Source: [`manual_assert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_assert.rs#L9).
