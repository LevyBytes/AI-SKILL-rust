# Concurrent tasks and messages

- Open when two loops should count at the same time without operating system threads. [Applying Concurrency with Async: Creating a New Task with `spawn_task`](spawning-a-task-beside-the-main-task.md).
- Open when a spawned task is cut off when the main async block ends. [Awaiting a task's join handle](awaiting-a-tasks-join-handle.md).
- Open when both futures should run to the end in one task, in a fair order. [Joining two futures with `trpl::join`](joining-two-futures-with-trpl-join.md).
- Open when awaiting `rx.recv()` in place of a blocking receive. [Sending Data Between Two Tasks Using Message Passing: Sending a message over an async channel](sending-a-message-over-an-async-channel.md).
- Open when reading from an async channel until it closes. [Receiving messages in a `while let` loop](receiving-messages-in-a-while-let-loop.md).
- Open when delayed messages all arrive at once because sending and receiving share a block. [Code Within One Async Block Executes Linearly](code-within-one-async-block-executes-linearly.md).
- Open when a program never ends because the sender is only borrowed and stays open. [Moving Ownership Into an Async Block with `async move`](moving-ownership-into-an-async-block.md).
- Open when three or more futures, such as several producers, should be awaited together. [Joining a Number of Futures with the `join!` Macro](joining-a-number-of-futures-with-the-join-macro.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
