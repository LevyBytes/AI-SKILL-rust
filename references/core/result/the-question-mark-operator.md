# `Result`: the `?` operator

## The question mark operator, `?`

When writing code that calls many functions that return the
[`Result`](result-enum/result-enum.md) type, the error handling can be tedious. The question mark
operator, [`?`](../ops/early-return/try-trait/try-trait.md), hides some of the boilerplate of propagating errors
up the call stack.

It replaces this:

```rust
# #![allow(dead_code)]
use std::fs::File;
use std::io::prelude::*;
use std::io;

struct Info {
    name: String,
    age: i32,
    rating: i32,
}

fn write_info(info: &Info) -> io::Result<()> {
    // Early return on error
    let mut file = match File::create("my_best_friends.txt") {
           Err(e) => return Err(e),
           Ok(f) => f,
    };
    if let Err(e) = file.write_all(format!("name: {}\n", info.name).as_bytes()) {
        return Err(e)
    }
    if let Err(e) = file.write_all(format!("age: {}\n", info.age).as_bytes()) {
        return Err(e)
    }
    if let Err(e) = file.write_all(format!("rating: {}\n", info.rating).as_bytes()) {
        return Err(e)
    }
    Ok(())
}
```

With this:

```rust
# #![allow(dead_code)]
use std::fs::File;
use std::io::prelude::*;
use std::io;

struct Info {
    name: String,
    age: i32,
    rating: i32,
}

fn write_info(info: &Info) -> io::Result<()> {
    let mut file = File::create("my_best_friends.txt")?;
    // Early return on error
    file.write_all(format!("name: {}\n", info.name).as_bytes())?;
    file.write_all(format!("age: {}\n", info.age).as_bytes())?;
    file.write_all(format!("rating: {}\n", info.rating).as_bytes())?;
    Ok(())
}
```

*It's much nicer!*

Ending the expression with [`?`](../ops/early-return/try-trait/try-trait.md) will result in the [`Ok`](result-enum/result-enum.md)'s unwrapped value, unless the result
is [`Err`](result-enum/result-enum.md), in which case [`Err`](result-enum/result-enum.md) is returned early from the enclosing function.

[`?`](../ops/early-return/try-trait/try-trait.md) can be used in functions that return [`Result`](result-enum/result-enum.md) because of the
early return of [`Err`](result-enum/result-enum.md) that it provides.

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs).
