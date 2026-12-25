# `clippy::for_unbounded_range` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.98.0.

Message: using a for loop over unbounded range such as `0..`

## What it does

Checks for unbounded for loops over char or integers.

## Why is this bad?

Using a unbounded range over char and integers will unexpectedly not handle overflows so it will lead to panics
or infinite loops.

Instead there should be a max value set, usually the `MAX` constant for a given type such as `'\0'..char::MAX`
or `250..u8::MAX`.

## Example

```rust,no_run
for i in 250u8.. {
  println!("{i}");
}
```

Use instead:

```rust,no_run
for i in 250u8..=u8::MAX {
  println!("{i}");
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L239).
