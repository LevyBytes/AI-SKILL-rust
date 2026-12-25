# Keyword `loop`

Loop indefinitely.

`loop` is used to define the simplest kind of loop supported in Rust. It runs the code inside
it until the code uses `break` or the program exits.

```rust
loop {
    println!("hello world forever!");
    # break;
}

let mut i = 1;
loop {
    println!("i is {i}");
    if i > 100 {
        break;
    }
    i *= 2;
}
assert_eq!(i, 128);
```

Unlike the other kinds of loops in Rust (`while`, `while let`, and `for`), loops can be used as
expressions that return values via `break`.

```rust
let mut i = 1;
let something = loop {
    i *= 2;
    if i > 100 {
        break i;
    }
};
assert_eq!(something, 128);
```

Every `break` in a loop has to have the same type. When it's not explicitly giving something,
`break;` returns `()`.

For more information on `loop` and loops in general, see the [Reference](../../language/statements-and-expressions/expressions/loop-expressions/loops-and-infinite-loops.md).

See also, [`for`](for-keyword.md), [`while`](while-keyword.md).

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L904).
