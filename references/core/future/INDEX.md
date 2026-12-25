# `std::future` module

- Open when implementing a future by hand or bounding on what an async operation returns. [`std::future::Future` trait, its `Output` type and the `std::future` module](future-trait.md).
- Open when writing or calling the method that drives a future, including waker registration and polling after completion. [`Future`: `poll`](future-poll.md).
- Open when a builder or other value should work with `.await` directly. [`std::future::IntoFuture` trait with its `Output` and `IntoFuture` types](into-future-trait.md).
- Open when turning a value into its future without awaiting it yet. [`IntoFuture`: `into_future`](into-future-method.md).
- Open when a value already at hand must be returned where a future is expected, or unwrapped again without polling. [`std::future`: `ready` and `Ready`](ready.md).
- Open when code needs a placeholder that never completes when awaited. [`std::future`: `pending` and `Pending`](pending.md).
- Open when a closure that receives the task context should act as a future. [`std::future`: `poll_fn` and `PollFn`](poll-fn.md).
- Open when a hand-written select or join polls inner futures inside the closure and they must stay pinned. [`std::future::poll_fn`: capturing pinned futures in the closure](poll-fn-capturing-a-pinned-state.md).
- Open when two or more async operations should make progress concurrently and all their results are needed. [`std::future::join` macro](join-macro.md).
- Open when a destructor would have to await, using the unstable asynchronous drop support. [`std::future`: `AsyncDrop` and `async_drop_in_place`](async-drop.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
