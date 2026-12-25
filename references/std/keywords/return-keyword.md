# Keyword `return`

Returns a value from a function.

A `return` marks the end of an execution path in a function:

```rust
fn foo() -> i32 {
    return 3;
}
assert_eq!(foo(), 3);
```

`return` is not needed when the returned value is the last expression in the
function. In this case the `;` is omitted:

```rust
fn foo() -> i32 {
    3
}
assert_eq!(foo(), 3);
```

`return` returns from the function immediately (an "early return"):

```rust,no_run
fn main() -> Result<(), &'static str> {
   let contents = "Hello, world!";

   if contents.contains("impossible!") {
       return Err("oh no!");
   }

   if contents.len() > 9000 {
       return Err("over 9000!");
   }

   Ok(())
}
```

Within [closures](../../book/functional-language-features-iterators/capturing-the-environment.md) and [`async`](async-and-await.md) blocks, `return` returns a value from within the closure or
`async` block, not from the parent function:

```rust
fn foo() -> i32 {
    let closure = || {
        return 5;
    };

    let future = async {
        return 10;
    };

    return 15;
}

assert_eq!(foo(), 15);
```

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1213).
