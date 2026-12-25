use std::thread;
use std::sync::atomic::{Ordering, AtomicBool};
use std::time::Duration;

static QUEUED: AtomicBool = AtomicBool::new(false);
static FLAG: AtomicBool = AtomicBool::new(false);

let parked_thread = thread::spawn(move || {
    println!("Thread spawned");
    // Signal that we are going to `park`. Between this store and our `park`, there may
    // be no other `park`, or else that `park` could consume our `unpark` token!
    QUEUED.store(true, Ordering::Release);
    // We want to wait until the flag is set. We *could* just spin, but using
    // park/unpark is more efficient.
    while !FLAG.load(Ordering::Acquire) {
        // We can *not* use `println!` here since that could use thread parking internally.
        thread::park();
        // We *could* get here spuriously, i.e., way before the 10ms below are over!
        // But that is no problem, we are in a loop until the flag is set anyway.
    }
    println!("Flag received");
});

// Let some time pass for the thread to be spawned.
thread::sleep(Duration::from_millis(10));

// Ensure the thread is about to park.
// This is crucial! It guarantees that the `unpark` below is not consumed
// by some other code in the parked thread (e.g. inside `println!`).
while !QUEUED.load(Ordering::Acquire) {
    // Spinning is of course inefficient; in practice, this would more likely be
    // a dequeue where we have no work to do if there's nobody queued.
    std::hint::spin_loop();
}

// Set the flag, and let the thread wake up.
// There is no race condition here: if `unpark`
// happens first, `park` will return immediately.
// There is also no other `park` that could consume this token,
// since we waited until the other thread got queued.
// Hence there is no risk of a deadlock.
FLAG.store(true, Ordering::Release);
println!("Unpark the thread");
parked_thread.thread().unpark();

parked_thread.join().unwrap();
