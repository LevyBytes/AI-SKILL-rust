# Destructuring: Tuples in `match`

## Destructuring

A `match` block can destructure items in a variety of ways.

* Destructuring Tuples
* [Destructuring Arrays and Slices](destructuring-arrays-and-slices.md)
* [Destructuring Enums](destructuring-enums.md)
* [Destructuring Pointers](destructuring-pointers-and-ref.md)
* [Destructuring Structures](destructuring-structs.md)

### See also:

[The Rust Reference for Destructuring](../../language/patterns/destructuring.md)

## Tuples

Tuples can be destructured in a `match` as follows:

```rust,editable
fn main() {
    let triple = (0, -2, 3);
    // TODO ^ Try different values for `triple`

    println!("Tell me about {:?}", triple);
    // Match can be used to destructure a tuple
    match triple {
        // Destructure the second and third elements
        (0, y, z) => println!("First is `0`, `y` is {:?}, and `z` is {:?}", y, z),
        (1, ..)  => println!("First is `1` and the rest doesn't matter"),
        (.., 2)  => println!("last is `2` and the rest doesn't matter"),
        (3, .., 4)  => println!("First is `3`, last is `4`, and the rest doesn't matter"),
        // `..` can be used to ignore the rest of the tuple
        _      => println!("It doesn't matter what they are"),
        // `_` means don't bind the value to a variable
    }
}
```

### See also:

[Tuples](../primitives/tuples.md)

Source: [`destructuring`](https://doc.rust-lang.org/1.100.1/rust-by-example/flow_control/match/destructuring.html), [`destructure_tuple`](https://doc.rust-lang.org/1.100.1/rust-by-example/flow_control/match/destructuring/destructure_tuple.html).
