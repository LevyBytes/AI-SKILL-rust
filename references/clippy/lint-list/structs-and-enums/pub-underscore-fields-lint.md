# `clippy::pub_underscore_fields` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.77.0.

Message: struct field prefixed with underscore and marked public

## What it does

Checks whether any field of the struct is prefixed with an `_` (underscore) and also marked
`pub` (public)

## Why is this bad?

Fields prefixed with an `_` are inferred as unused, which suggests it should not be marked
as `pub`, because marking it as `pub` infers it will be used.

## Example

```rust
struct FileHandle {
    pub _descriptor: usize,
}
```

Use instead:

```rust
struct FileHandle {
    _descriptor: usize,
}
```

OR

```rust
struct FileHandle {
    pub descriptor: usize,
}
```

## Configuration

- [`pub-underscore-fields-behavior`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#pub-underscore-fields-behavior): Lint "public" fields in a struct that are prefixed with an underscore based on their exported visibility, or whether they are marked as "pub". (default: `"PubliclyExported"`)

Source: [`pub_underscore_fields.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/pub_underscore_fields.rs#L11).
