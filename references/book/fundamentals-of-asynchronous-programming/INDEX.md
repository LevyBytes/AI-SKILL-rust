# Fundamentals of Asynchronous Programming: Async, Await, Futures, and Streams

- Open when asking which waiting operations gain from async and how blocking calls hold a thread. [Fundamentals of Asynchronous Programming: Async, Await, Futures, and Streams](why-asynchronous-programming.md).
- Open when telling CPU-bound from I/O-bound work and seeing how tasks interleave on one core. [Parallelism and Concurrency](parallelism-and-concurrency.md).
- Open when writing a first `async fn`, running it from `main` or racing two futures. [Futures and `async` functions](futures/INDEX.md).
- Open when running async tasks side by side and passing values between them. [Concurrent tasks and messages](tasks-and-messages/INDEX.md).
- Open when a future blocks others with long work, or should give up after a time limit. [Yielding control and timeouts](yielding-and-timeouts/INDEX.md).
- Open when receiving a sequence of values over time, asynchronously. [Streams](streams/INDEX.md).
- Open when reading what `poll` does, or an error says that a future cannot be unpinned. [The `Future`, `Pin` and `Unpin` traits](future-and-pin-traits/INDEX.md).
- Open when weighing operating system threads against tasks for CPU-heavy or I/O-heavy work. [Putting It All Together: Futures, Tasks, and Threads: Choosing between threads and async](choosing-between-threads-and-async.md).
- Open when blocking work on a thread should send results to async code. [Combining a thread with an async block](combining-a-thread-with-an-async-block.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
