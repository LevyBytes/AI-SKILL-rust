# `Drop`: drop order of fields and variables

## Drop order

Which of our two `HasDrop` drops first, though? For structs, it's the same
order that they're declared: first `one`, then `two`. If you'd like to try
this yourself, you can modify `HasDrop` above to contain some data, like an
integer, and then use it in the `println!` inside of `Drop`. This behavior is
guaranteed by the language.

Unlike for structs, local variables are dropped in reverse order:

```rust
struct Foo;

impl Drop for Foo {
    fn drop(&mut self) {
        println!("Dropping Foo!")
    }
}

struct Bar;

impl Drop for Bar {
    fn drop(&mut self) {
        println!("Dropping Bar!")
    }
}

fn main() {
    let _foo = Foo;
    let _bar = Bar;
}
```

This will print

```text
Dropping Bar!
Dropping Foo!
```

Please see [the reference](../../../language/type-system/destructors/destructors.md) for the full rules.

Source: [`drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/drop.rs#L209).
