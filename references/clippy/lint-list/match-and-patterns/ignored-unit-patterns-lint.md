# `clippy::ignored_unit_patterns` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.73.0.

Message: suggest replacing `_` by `()` in patterns where appropriate

## What it does

Checks for usage of `_` in patterns of type `()`.

## Why is this bad?

Matching with `()` explicitly instead of `_` outlines
the fact that the pattern contains no data. Also it
would detect a type change that `_` would ignore.

## Example

```rust,no_run
match std::fs::create_dir("tmp-work-dir") {
    Ok(_) => println!("Working directory created"),
    Err(s) => eprintln!("Could not create directory: {s}"),
}
```

Use instead:

```rust,no_run
match std::fs::create_dir("tmp-work-dir") {
    Ok(()) => println!("Working directory created"),
    Err(s) => eprintln!("Could not create directory: {s}"),
}
```

Source: [`ignored_unit_patterns.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ignored_unit_patterns.rs#L7).
