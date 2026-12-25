# `File` locking

- Open when waiting until an exclusive or shared lock on a file is free. [`File`: `lock` and `lock_shared`](lock-and-lock-shared.md).
- Open when an exclusive lock is wanted only if it is free right now. [`File`: `try_lock`](try-lock.md).
- Open when a reader wants a shared lock only if no writer holds the file right now. [`File`: `try_lock_shared`](try-lock-shared.md).
- Open when a file lock must be released before the file is closed. [`File`: `unlock`](unlock.md).
- Open when handling the result of `File::try_lock`, where another holder of the lock differs from an I/O error. [`std::fs::TryLockError` enum](try-lock-error-enum.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
