# `std::io` module: reading standard input and writing standard output

## Standard input and output

A very common source of input is standard input:

```rust,no_run
use std::io;

fn main() -> io::Result<()> {
    let mut input = String::new();

    io::stdin().read_line(&mut input)?;

    println!("You typed: {}", input.trim());
    Ok(())
}
```

Note that you cannot use the [`?` operator](../../book/appendix/operators.md) in functions that do not return
a [`Result<T, E>`](../../core/result/result-enum/result-enum.md). Instead, you can call [`.unwrap()`](../../core/result/result-enum/unwrap.md)
or `match` on the return value to catch any possible errors:

```rust,no_run
use std::io;

let mut input = String::new();

io::stdin().read_line(&mut input).unwrap();
```

And a very common source of output is standard output:

```rust,no_run
use std::io;
use std::io::prelude::*;

fn main() -> io::Result<()> {
    io::stdout().write(&[42])?;
    Ok(())
}
```

Of course, using [`io::stdout`](stdout-function.md) directly is less common than something like
[`println!`](../macros/println-macro.md).

Source: [`io`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/mod.rs).
