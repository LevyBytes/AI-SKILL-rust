# A thread pool for the web server

- Open when showing that a `/sleep` page delays every other visitor. [From a Single-Threaded to a Multithreaded Server: Simulating a Slow Request](simulating-a-slow-request.md).
- Open when asking how a fixed group of threads and a queue limit the load, and what other designs exist. [Improving Throughput with a Thread Pool](improving-throughput-with-a-thread-pool.md).
- Open when trying the simplest concurrent server, which sets no limit on threads. [Spawning a Thread for Each Request](spawning-a-thread-for-each-request.md).
- Open when writing the calls `ThreadPool::new(4)` and `pool.execute` before the type exists. [Creating a Finite Number of Threads: the interface of `ThreadPool`](creating-a-finite-number-of-threads.md).
- Open when letting `cargo check` say which type and `new` function to write next. [Building `ThreadPool` Using Compiler-Driven Development: Creating a `ThreadPool` type from compiler errors](creating-a-thread-pool-type-from-compiler-errors.md).
- Open when choosing the bounds `FnOnce() + Send + 'static` by comparison with `thread::spawn`. [Adding an `execute` method that takes a closure](adding-an-execute-method-that-takes-a-closure.md).
- Open when a pool of zero threads should panic, and the code so far compiles but does nothing. [Validating the Number of Threads in `new`](validating-the-number-of-threads-in-new.md).
- Open when holding `JoinHandle<()>` values in a vector with a known capacity. [Creating Space to Store the Threads](creating-space-to-store-the-threads.md).
- Open when a thread should start first and receive its code later. [Sending Code from the `ThreadPool` to a Thread: a `Worker` struct that holds a thread](a-worker-struct-that-holds-a-thread.md).
- Open when asking why `Worker` stays private, or thread creation may fail for lack of resources. [Creating workers with an id](creating-workers-with-an-id.md).
- Open when the pool should hold the sender and each worker the receiver. [Sending Requests to Threads via Channels: a channel that carries jobs](a-channel-that-carries-jobs.md).
- Open when the compiler reports E0382 because an `mpsc` receiver cannot be cloned. [Passing the receiver to every worker fails](passing-the-receiver-to-every-worker-fails.md).
- Open when several workers should take jobs from one queue, one at a time. [Sharing the receiver with `Arc` and `Mutex`](sharing-the-receiver-with-arc-and-mutex.md).
- Open when boxing closures as `Box<dyn FnOnce() + Send + 'static>` and calling them in a worker's loop. [Implementing the `execute` Method: sending and running jobs](sending-and-running-jobs.md).
- Open when checking which worker took which request, or rewriting the loop around `recv`. [Output of a working thread pool, and a `while let` version of the worker loop](output-of-a-working-thread-pool.md).
- Open when a mutex guard in a loop condition keeps other threads waiting during the body. [Why `while let` holds the lock too long](why-while-let-holds-the-lock-too-long.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
