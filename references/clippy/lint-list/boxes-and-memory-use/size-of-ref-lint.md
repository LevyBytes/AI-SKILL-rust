# `clippy::size_of_ref` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.68.0.

Message: Argument to `size_of_val()` is a double-reference, which is almost certainly unintended

## What it does

Checks for calls to `size_of_val()` where the argument is
a reference to a reference.

## Why is this bad?

Calling `size_of_val()` with a reference to a reference as the argument
yields the size of the reference-type, not the size of the value behind
the reference.

## Example

```rust,no_run
struct Foo {
    buffer: [u8],
}

impl Foo {
    fn size(&self) -> usize {
        // Note that `&self` as an argument is a `&&Foo`: Because `self`
        // is already a reference, `&self` is a double-reference.
        // The return value of `size_of_val()` therefore is the
        // size of the reference-type, not the size of `self`.
        size_of_val(&self)
    }
}
```

Use instead:

```rust,no_run
struct Foo {
    buffer: [u8],
}

impl Foo {
    fn size(&self) -> usize {
        // Correct
        size_of_val(self)
    }
}
```

Source: [`size_of_ref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/size_of_ref.rs#L8).
