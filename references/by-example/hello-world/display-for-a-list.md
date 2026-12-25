# Testcase: List: implementing `Display` for a vector wrapper

Implementing `fmt::Display` for a structure where the elements must each be
handled sequentially is tricky. The problem is that each `write!` generates a
`fmt::Result`. Proper handling of this requires dealing with *all* the
results. Rust provides the `?` operator for exactly this purpose.

Using `?` on `write!` looks like this:

```rust,ignore
// Try `write!` to see if it errors. If it errors, return
// the error. Otherwise continue.
write!(f, "{}", value)?;
```

With `?` available, implementing `fmt::Display` for a `Vec` is
straightforward:

```rust,editable
use std::fmt; // Import the `fmt` module.

// Define a structure named `List` containing a `Vec`.
struct List(Vec<i32>);

impl fmt::Display for List {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        // Create a reference to the Vec<i32> stored in the List struct.
        let vec = &self.0;

        write!(f, "[")?;

        // Iterate over `v` in `vec` while enumerating the iteration
        // index in `index`.
        for (index, v) in vec.iter().enumerate() {
            // For every element except the first, add a comma.
            // Use the ? operator to return on errors.
            if index != 0 { write!(f, ", ")?; }
            write!(f, "{}", v)?;
        }

        // Close the opened bracket and return a fmt::Result value.
        write!(f, "]")
    }
}

fn main() {
    let v = List(vec![1, 2, 3]);
    println!("{}", v);
}
```

## Activity

Try changing the program so that the index of each element in the vector is also
printed. The new output should look like this:

```rust,ignore
[0: 1, 1: 2, 2: 3]
```

## See also:

[`for`](../flow-of-control/for-and-range.md), [`ref`](../scoping-rules/the-ref-pattern.md), [`Result`](../std-library-types/result.md), [`struct`](../custom-types/structures.md),
[`?`](../std-library-types/the-question-mark-operator.md), and [`vec!`](../std-library-types/vectors.md)

Source: [`testcase_list`](https://doc.rust-lang.org/1.100.1/rust-by-example/hello/print/print_display/testcase_list.html).
