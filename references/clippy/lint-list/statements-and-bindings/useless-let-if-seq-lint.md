# `clippy::useless_let_if_seq` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: pre 1.29.0.

Message: unidiomatic `let mut` declaration followed by initialization in `if`

## What it does

Checks for variable declarations immediately followed by a
conditional affectation.

## Why is this bad?

This is not idiomatic Rust.

## Example

```rust,ignore
let foo;

if bar() {
    foo = 42;
} else {
    foo = 0;
}

let mut baz = None;

if bar() {
    baz = Some(42);
}
```

should be written

```rust,ignore
let foo = if bar() {
    42
} else {
    0
};

let baz = if bar() {
    Some(42)
} else {
    None
};
```

Source: [`let_if_seq.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/let_if_seq.rs#L10).
