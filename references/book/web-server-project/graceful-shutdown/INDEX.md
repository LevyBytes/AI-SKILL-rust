# Graceful shutdown and cleanup

- Open when asking why ctrl-C is not enough and which steps the last part of the project takes. [Graceful Shutdown and Cleanup: what must happen when the server stops](goals-of-the-shutdown.md).
- Open when joining each thread fails with E0507 until the vector is drained. [Implementing the `Drop` Trait on `ThreadPool`](implementing-the-drop-trait-on-thread-pool.md).
- Open when `join` hangs because workers still wait for messages. [Signaling to the Threads to Stop Listening for Jobs: Dropping the sender so workers can stop](dropping-the-sender-so-workers-can-stop.md).
- Open when testing the shutdown with `take(2)`, or wanting the full code of the finished server. [Serving two requests and shutting down](serving-two-requests-and-shutting-down.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
