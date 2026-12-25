# `clippy::case_sensitive_file_extension_comparisons` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.51.0.

Message: Checks for calls to ends_with with case-sensitive file extensions

## What it does

Checks for calls to `ends_with` with possible file extensions
and suggests to use a case-insensitive approach instead.

## Why is this bad?

`ends_with` is case-sensitive and may not detect files with a valid extension.

## Example

```rust,no_run
fn is_rust_file(filename: &str) -> bool {
    filename.ends_with(".rs")
}
```

Use instead:

```rust,no_run
fn is_rust_file(filename: &str) -> bool {
    let filename = std::path::Path::new(filename);
    filename.extension()
        .map_or(false, |ext| ext.eq_ignore_ascii_case("rs"))
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L291).
