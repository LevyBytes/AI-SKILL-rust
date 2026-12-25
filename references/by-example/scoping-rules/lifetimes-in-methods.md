# Lifetimes in Methods

Methods are annotated similarly to functions:

```rust,editable
struct Owner(i32);

impl Owner {
    // Annotate lifetimes as in a standalone function.
    fn add_one<'a>(&'a mut self) { self.0 += 1; }
    fn print<'a>(&'a self) {
        println!("`print`: {}", self.0);
    }
}

fn main() {
    let mut owner = Owner(18);

    owner.add_one();
    owner.print();
}
```

## See also:

[methods](../functions/associated-functions-and-methods.md)

Source: [`methods`](https://doc.rust-lang.org/1.100.1/rust-by-example/scope/lifetime/methods.html).
