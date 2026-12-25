# `std::dbg!`: examples with method calls, recursion, moved values and several arguments

## Further examples

With a method call:

```rust
fn foo(n: usize) {
    if let Some(_) = dbg!(n.checked_sub(4)) {
        // ...
    }
}

foo(3)
```

This prints to [stderr](<https:/en.wikipedia.org/wiki/Standard_streams#Standard_error_(stderr)>):

```text,ignore
[src/main.rs:2:22] n.checked_sub(4) = None
```

Naive factorial implementation:

```rust
fn factorial(n: u32) -> u32 {
    if dbg!(n <= 1) {
        dbg!(1)
    } else {
        dbg!(n * factorial(n - 1))
    }
}

dbg!(factorial(4));
```

This prints to [stderr](<https:/en.wikipedia.org/wiki/Standard_streams#Standard_error_(stderr)>):

```text,ignore
[src/main.rs:2:8] n <= 1 = false
[src/main.rs:2:8] n <= 1 = false
[src/main.rs:2:8] n <= 1 = false
[src/main.rs:2:8] n <= 1 = true
[src/main.rs:3:9] 1 = 1
[src/main.rs:7:9] n * factorial(n - 1) = 2
[src/main.rs:7:9] n * factorial(n - 1) = 6
[src/main.rs:7:9] n * factorial(n - 1) = 24
[src/main.rs:9:1] factorial(4) = 24
```

The `dbg!(..)` macro moves the input:

```rust,compile_fail
/// A wrapper around `usize` which importantly is not Copyable.
#[derive(Debug)]
struct NoCopy(usize);

let a = NoCopy(42);
let _ = dbg!(a); // <-- `a` is moved here.
let _ = dbg!(a); // <-- `a` is moved again; error!
```

You can also use `dbg!()` without a value to just print the
file and line whenever it's reached.

Finally, if you want to `dbg!(..)` multiple values, it will treat them as
a tuple (and return it, too):

```rust
assert_eq!(dbg!(1usize, 2u32), (1, 2));
```

However, a single argument with a trailing comma will still not be treated
as a tuple, following the convention of ignoring trailing commas in macro
invocations. You can use a 1-tuple directly if you need one:

```rust
assert_eq!(1, dbg!(1u32,)); // trailing comma ignored
assert_eq!((1,), dbg!((1u32,))); // 1-tuple
```

Source: [`macros.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/macros.rs#L358).
