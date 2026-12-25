# `clippy::redundant_at_rest_pattern` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.72.0.

Message: checks for `[all @ ..]` where `all` would suffice

## What it does

Checks for `[all @ ..]` patterns.

## Why is this bad?

In all cases, `all` works fine and can often make code simpler, as you possibly won't need
to convert from say a `Vec` to a slice by dereferencing.

## Example

```rust,ignore
if let [all @ ..] = &*v {
    // NOTE: Type is a slice here
    println!("all elements: {all:#?}");
}
```

Use instead:

```rust,ignore
if let all = v {
    // NOTE: Type is a `Vec` here
    println!("all elements: {all:#?}");
}
// or
println!("all elements: {v:#?}");
```

Source: [`misc_early/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc_early/mod.rs#L65).
