# `std::ops`: passing `FnMut` and `FnOnce` closures as parameters

Taking a [`FnMut`](fn-mut-trait.md) as a parameter:

```rust
fn do_twice<F>(mut func: F)
    where F: FnMut()
{
    func();
    func();
}

let mut x: usize = 1;
{
    let add_two_to_x = || x += 2;
    do_twice(add_two_to_x);
}

assert_eq!(x, 5);
```

Taking a [`FnOnce`](fn-once-trait.md) as a parameter:

```rust
fn consume_with_relish<F>(func: F)
    where F: FnOnce() -> String
{
    // `func` consumes its captured variables, so it cannot be run more
    // than once
    println!("Consumed: {}", func());

    println!("Delicious!");

    // Attempting to invoke `func()` again will throw a `use of moved
    // value` error for `func`
}

let x = String::from("x");
let consume_and_return_x = move || x;
consume_with_relish(consume_and_return_x);

// `consume_and_return_x` can no longer be invoked at this point
```

Source: [`ops`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/mod.rs).
