# Building Our Own Async Abstractions: the interface of a `timeout` function

We can also compose futures together to create new patterns. For example, we can
build a `timeout` function with async building blocks we already have. When
we’re done, the result will be another building block we could use to create
still more async abstractions.

Listing 17-18 shows how we would expect this `timeout` to work with a slow
future.

Filename: src/main.rs

```rust,ignore,does_not_compile
# extern crate trpl; // required for mdbook test
#
# use std::time::Duration;
#
# fn main() {
#     trpl::block_on(async {
        let slow = async {
            trpl::sleep(Duration::from_secs(5)).await;
            "Finally finished"
        };

        match timeout(slow, Duration::from_secs(2)).await {
            Ok(message) => println!("Succeeded with '{message}'"),
            Err(duration) => {
                println!("Failed after {} seconds", duration.as_secs())
            }
        }
#     });
# }
```

Listing 17-18: Using our imagined `timeout` to run a slow operation with a time limit

Let’s implement this! To begin, let’s think about the API for `timeout`:

- It needs to be an async function itself so we can await it.
- Its first parameter should be a future to run. We can make it generic to allow
  it to work with any future.
- Its second parameter will be the maximum time to wait. If we use a `Duration`,
  that will make it easy to pass along to `trpl::sleep`.
- It should return a `Result`. If the future completes successfully, the
  `Result` will be `Ok` with the value produced by the future. If the timeout
  elapses first, the `Result` will be `Err` with the duration that the timeout
  waited for.

Listing 17-19 shows this declaration.

Filename: src/main.rs

```rust,ignore,does_not_compile
# extern crate trpl; // required for mdbook test
#
# use std::time::Duration;
#
# fn main() {
#     trpl::block_on(async {
#         let slow = async {
#             trpl::sleep(Duration::from_secs(5)).await;
#             "Finally finished"
#         };
#
#         match timeout(slow, Duration::from_secs(2)).await {
#             Ok(message) => println!("Succeeded with '{message}'"),
#             Err(duration) => {
#                 println!("Failed after {} seconds", duration.as_secs())
#             }
#         }
#     });
# }
#
async fn timeout<F: Future>(
    future_to_try: F,
    max_time: Duration,
) -> Result<F::Output, Duration> {
    // Here is where our implementation will go!
}
```

Listing 17-19: Defining the signature of `timeout`

Source: [`ch17-03`](https://doc.rust-lang.org/1.100.1/book/ch17-03-more-futures.html#building-our-own-async-abstractions).
