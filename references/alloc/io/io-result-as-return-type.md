# `std::io`: returning `io::Result`

## io::Result

Last, but certainly not least, is [`io::Result`](../../core/io/result-alias.md). This type is used
as the return type of many `std::io` functions that can cause an error, and
can be returned from your own functions as well. Many of the examples in this
module use the [`?` operator](../../book/appendix/operators.md):

```rust,no_run
use std::io;

# #[allow(dead_code)]
fn read_input() -> io::Result<()> {
    let mut input = String::new();

    io::stdin().read_line(&mut input)?;

    println!("You typed: {}", input.trim());

    Ok(())
}
```

The return type of `read_input()`, [`io::Result<()>`](../../core/io/result-alias.md), is a very
common type for functions which don't have a 'real' return value, but do want to
return errors if they happen. In this case, the only purpose of this function is
to read the line and print it, so we use `()`.

Source: [`io`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/mod.rs).
