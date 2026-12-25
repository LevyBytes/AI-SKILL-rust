# Flow of Control

An integral part of any programming language are ways to modify control flow:
`if`/`else`, `for`, and others. Let's talk about them in Rust.

- Open when branching on a number and assigning the result of the branches. [`if`/`else`](if-else.md).
- Open when repeating forever and skipping or ending an iteration. [`loop` with `break` and `continue`](loop.md).
- Open when an inner loop should break the outer one through `'outer`. [Nesting and labels](nesting-and-labels.md).
- Open when `break counter * 2;` should give a value to `let`. [Returning from loops](returning-from-loops.md).
- Open when a FizzBuzz program should run as long as a condition holds. [`while`](while.md).
- Open when counting with `1..101` or the inclusive `1..=100`. [`for` loops: for and range](for-and-range.md).
- Open when choosing between `iter`, `into_iter` and `iter_mut` for a loop over names. [`for` and iterators](for-and-iterators.md).
- Open when matching one value, several values or an inclusive range, or turning a `bool` into a number. [`match`](match.md).
- Open when picking an arm by the first or last element with `..` in the middle. [Destructuring: Tuples in `match`](destructuring-tuples.md).
- Open when binding the first element and the rest of a list with `tail @ ..`. [Destructuring arrays/slices in `match`](destructuring-arrays-and-slices.md).
- Open when an arm should name the parts of a color variant such as `RGB(r, g, b)`. [Destructuring enums in `match`](destructuring-enums.md).
- Open when choosing between `*`, `&val`, `ref` and `ref mut` when a reference is matched. [Destructuring pointers/ref in `match`](destructuring-pointers-and-ref.md).
- Open when renaming fields in a pattern or ignoring some with `..`. [Destructuring structs in `match` and `let`](destructuring-structs.md).
- Open when an arm needs an `if` condition, and the compiler still asks for a catch-all. [Guards in `match` arms](guards.md).
- Open when an arm tests a range and also needs the value, as in `n @ 1..=12`. [Binding with `@` in `match`](binding.md).
- Open when a `match` on `Option` has an arm that does nothing. [`if let`: matching one pattern with `if let` and `else`](if-let.md).
- Open when comparing a variant with `==` fails because the enum derives nothing. [`if let` on enums without `PartialEq`](if-let-on-enums-without-partial-eq.md).
- Open when a refutable pattern should bind or else return, break or panic. [`let-else`](let-else.md).
- Open when a loop with a `match` and `break` counts through `Some` values. [`while let`](while-let.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`flow_control`](https://doc.rust-lang.org/1.100.1/rust-by-example/flow_control.html).
