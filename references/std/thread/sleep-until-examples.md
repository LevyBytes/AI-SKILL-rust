# `std::thread::sleep_until`: fixed frame rate and retry examples

## Examples

A simple game loop that limits the game to 60 frames per second.

```rust,no_run
#![feature(thread_sleep_until)]
# use std::time::{Duration, Instant};
# use std::thread;
#
# fn update() {}
# fn render() {}
#
let max_fps = 60.0;
let frame_time = Duration::from_secs_f32(1.0/max_fps);
let mut next_frame = Instant::now();
loop {
    thread::sleep_until(next_frame);
    next_frame += frame_time;
    update();
    render();
}
```

A slow API we must not call too fast and which takes a few
tries before succeeding. By using `sleep_until` the time the
API call takes does not influence when we retry or when we give up

```rust,no_run
#![feature(thread_sleep_until)]
# use std::time::{Duration, Instant};
# use std::thread;
#
# enum Status {
#     Ready(usize),
#     Waiting,
# }
# fn slow_web_api_call() -> Status { Status::Ready(42) }
#
# const MAX_DURATION: Duration = Duration::from_secs(10);
#
# fn try_api_call() -> Result<usize, ()> {
let deadline = Instant::now() + MAX_DURATION;
let delay = Duration::from_millis(250);
let mut next_attempt = Instant::now();
loop {
    if Instant::now() > deadline {
        break Err(());
    }
    if let Status::Ready(data) = slow_web_api_call() {
        break Ok(data);
    }

    next_attempt = deadline.min(next_attempt + delay);
    thread::sleep_until(next_attempt);
}
# }
# let _data = try_api_call();
```

Source: [`functions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/functions.rs#L394).
