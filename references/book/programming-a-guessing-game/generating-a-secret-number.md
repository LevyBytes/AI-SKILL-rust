# Generating a Secret Number: why the `rand` crate is needed

Next, we need to generate a secret number that the user will try to guess. The
secret number should be different every time so that the game is fun to play
more than once. We’ll use a random number between 1 and 100 so that the game
isn’t too difficult. Rust doesn’t yet include random number functionality in
its standard library. However, the Rust team does provide a [`rand`
crate](https://crates.io/crates/rand) with said functionality.

Source: [`ch02-00`](https://doc.rust-lang.org/1.100.1/book/ch02-00-guessing-game-tutorial.html#generating-a-secret-number).
