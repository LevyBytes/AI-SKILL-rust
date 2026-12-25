# Sharing Data: why `Box` cannot share a cons list

Let’s return to our cons list example in Listing 15-5. Recall that we defined
it using `Box<T>`. This time, we’ll create two lists that both share ownership
of a third list. Conceptually, this looks similar to Figure 15-3.

![A linked list with the label 'a' pointing to three elements. The first element contains the integer 5 and points to the second element. Th e second element contains the integer 10 and points to the third element. The third element contains the value 'Nil' that signifies the end of the l ist; it does not point anywhere. A linked list with the label 'b' points to an element that contains the integer 3 and points to the first element o f list 'a'. A linked list with the label 'c' points to an element that contains the integer 4 and also points to the first element of list 'a' so th at the tails of lists 'b' and 'c' are both list 'a'.](../../../../assets/book/images/trpl15-03.svg)

Figure 15-3: Two lists, `b` and `c`, sharing ownership of
a third list, `a`

We’ll create list `a` that contains `5` and then `10`. Then, we’ll make two
more lists: `b` that starts with `3` and `c` that starts with `4`. Both the `b`
and `c` lists will then continue on to the first `a` list containing `5` and
`10`. In other words, both lists will share the first list containing `5` and
`10`.

Trying to implement this scenario using our definition of `List` with `Box<T>`
won’t work, as shown in Listing 15-17.

Filename: src/main.rs

```rust,ignore,does_not_compile
enum List {
    Cons(i32, Box<List>),
    Nil,
}

use crate::List::{Cons, Nil};

fn main() {
    let a = Cons(5, Box::new(Cons(10, Box::new(Nil))));
    let b = Cons(3, Box::new(a));
    let c = Cons(4, Box::new(a));
}
```

Listing 15-17: Demonstrating that we’re not allowed to have two lists using `Box<T>` that try to share ownership of a third list

When we compile this code, we get this error:

```console
$ cargo run
   Compiling cons-list v0.1.0 (file:///projects/cons-list)
error[E0382]: use of moved value: `a`
  --> src/main.rs:11:30
   |
 9 |     let a = Cons(5, Box::new(Cons(10, Box::new(Nil))));
   |         - move occurs because `a` has type `List`, which does not implement the `Copy` trait
10 |     let b = Cons(3, Box::new(a));
   |                              - value moved here
11 |     let c = Cons(4, Box::new(a));
   |                              ^ value used here after move
   |
note: if `List` implemented `Clone`, you could clone the value
  --> src/main.rs:1:1
   |
 1 | enum List {
   | ^^^^^^^^^ consider implementing `Clone` for this type
...
10 |     let b = Cons(3, Box::new(a));
   |                              - you could clone this value

For more information about this error, try `rustc --explain E0382`.
error: could not compile `cons-list` (bin "cons-list") due to 1 previous error
```

Source: [`ch15-04`](https://doc.rust-lang.org/1.100.1/book/ch15-04-rc.html#sharing-data).
