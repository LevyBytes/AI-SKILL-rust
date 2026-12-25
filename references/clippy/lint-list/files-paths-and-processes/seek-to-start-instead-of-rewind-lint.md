# `clippy::seek_to_start_instead_of_rewind` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.67.0.

Message: jumping to the start of stream using `seek` method

## What it does

Checks for jumps to the start of a stream that implements `Seek`
and uses the `seek` method providing `Start` as parameter.

## Why is this bad?

Readability. There is a specific method that was implemented for
this exact scenario.

## Example

```rust,no_run
# use std::io;
fn foo<T: io::Seek>(t: &mut T) {
    t.seek(io::SeekFrom::Start(0));
}
```

Use instead:

```rust,no_run
# use std::io;
fn foo<T: io::Seek>(t: &mut T) {
    t.rewind();
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3553).
