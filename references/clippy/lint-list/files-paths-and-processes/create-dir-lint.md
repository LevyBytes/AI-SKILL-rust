# `clippy::create_dir` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.48.0.

Message: calling `std::fs::create_dir` instead of `std::fs::create_dir_all`

## What it does

Checks usage of `std::fs::create_dir` and suggest using `std::fs::create_dir_all` instead.

## Why restrict this?

Sometimes `std::fs::create_dir` is mistakenly chosen over `std::fs::create_dir_all`,
resulting in failure when more than one directory needs to be created or when the directory already exists.
Crates which never need to specifically create a single directory may wish to prevent this mistake.

## Example

```rust,ignore
std::fs::create_dir("foo");
```

Use instead:

```rust,ignore
std::fs::create_dir_all("foo");
```

Source: [`create_dir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/create_dir.rs#L7).
