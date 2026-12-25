# Generating a Random Number

Let’s start using `rand` to generate a number to guess. The next step is to
update _src/main.rs_, as shown in Listing 2-3.

Filename: src/main.rs

```rust,ignore
use std::io;

use rand::prelude::*;

fn main() {
    println!("Guess the number!");

    let secret_number = rand::rng().random_range(1..=100);

    println!("The secret number is: {secret_number}");

    println!("Please input your guess.");

    let mut guess = String::new();

    io::stdin()
        .read_line(&mut guess)
        .expect("Failed to read line");

    println!("You guessed: {guess}");
}
```

Listing 2-3: Adding code to generate a random number

First, we add the line `use rand::prelude::*;`. The `prelude` module contains
the most commonly used parts of the `rand` crate, and `use` makes those items
available in our program's scope.

Next, we’re adding two lines in the middle. In the first line, we call the
`rand::rng` function that gives us the particular random number generator we’re
going to use: one that is local to the current thread of execution and is
seeded by the operating system. Then, we call the `random_range` method on the
random number generator. This method is defined by the `RngExt` trait that is
part of the `rand::prelude` module that we brought into scope with the `use rand::prelude::*;` statement. The `random_range` method takes a range
expression as an argument and generates a random number in the range. The kind
of range expression we’re using here takes the form `start..=end` and is
inclusive on the lower and upper bounds, so we need to specify `1..=100` to
request a number between 1 and 100.

> Note: You won’t just know what to bring into scope and which methods and
> functions to call from a crate, so each crate has documentation with
> instructions for using it. Another neat feature of Cargo is that running the
> `cargo doc --open` command will build documentation provided by all your
> dependencies locally and open it in your browser. If you’re interested in
> other functionality in the `rand` crate, for example, run `cargo doc --open`
> and click `rand` in the sidebar on the left.

The second new line prints the secret number. This is useful while we’re
developing the program to be able to test it, but we’ll delete it from the
final version. It’s not much of a game if the program prints the answer as soon
as it starts!

Try running the program a few times:

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 7
Please input your guess.
4
You guessed: 4

$ cargo run
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 83
Please input your guess.
5
You guessed: 5
```

You should get different random numbers, and they should all be numbers between
1 and 100. If you get warnings, they are safe to ignore. If you get errors,
please check that you have `rand = "0.10.1"` in your *Cargo.toml* as future
versions of `rand` may have a different API, but any version in the `0.10`
series should work with the code in this chapter.

Source: [`ch02-00`](https://doc.rust-lang.org/1.100.1/book/ch02-00-guessing-game-tutorial.html#generating-a-random-number).
