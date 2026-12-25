# `clippy::self_assignment` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.48.0.

Message: explicit self-assignment

## What it does

Checks for explicit self-assignments.

## Why is this bad?

Self-assignments are redundant and unlikely to be
intentional.

## Known problems

If expression contains any deref coercions or
indexing operations they are assumed not to have any side effects.

## Example

```rust,no_run
struct Event {
    x: i32,
}

fn copy_position(a: &mut Event, b: &Event) {
    a.x = a.x;
}
```

Should be:

```rust,no_run
struct Event {
    x: i32,
}

fn copy_position(a: &mut Event, b: &Event) {
    a.x = b.x;
}
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L928).
