# Adding `else` to `if let`

Or we could use an `if let` and `else` expression, like this:

```rust
# #[derive(Debug)]
# enum UsState {
#     Alabama,
#     Alaska,
#     // --snip--
# }
#
# enum Coin {
#     Penny,
#     Nickel,
#     Dime,
#     Quarter(UsState),
# }
#
# fn main() {
#     let coin = Coin::Penny;
    let mut count = 0;
    if let Coin::Quarter(state) = coin {
        println!("State quarter from {state:?}!");
    } else {
        count += 1;
    }
# }
```

Source: [`ch06-03`](https://doc.rust-lang.org/1.100.1/book/ch06-03-if-let.html).
