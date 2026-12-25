# `clippy::confusing_method_to_numeric_cast` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.89.0.

Message: casting a primitive method pointer to any integer type

## What it does

Checks for casts of a primitive method pointer like `max`/`min` to any integer type.

## Why restrict this?

Casting a function pointer to an integer can have surprising results and can occur
accidentally if parentheses are omitted from a function call. If you aren't doing anything
low-level with function pointers then you can opt out of casting functions to integers in
order to avoid mistakes. Alternatively, you can use this lint to audit all uses of function
pointer casts in your code.

## Example

```rust,no_run
let _ = u16::max as usize;
```

Use instead:

```rust,no_run
let _ = u16::MAX as usize;
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L516).
