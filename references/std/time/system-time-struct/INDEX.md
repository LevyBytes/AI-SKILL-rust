# `std::time::SystemTime` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `SystemTime`, a measurement of the system clock, useful for talking to external entities like the file system or other processes. [`std::time::SystemTime` struct](system-time-struct.md).
- Open when converting this type to or from seconds since 1970-01-01 UTC. [`SystemTime`: `UNIX_EPOCH`](unix-epoch.md).
- Open when a timestamp needs the latest or earliest value the platform can hold. [`SystemTime`: `MAX` and `MIN`](max-and-min.md).
- Open when reading the system clock, or how long ago a time was, which fails if that time is later than now. [`SystemTime`: `now` and `elapsed`](now-and-elapsed.md).
- Open when converting to seconds since the Unix epoch, or when the earlier time may be later. [`SystemTime`: `duration_since` and `saturating_duration_since`](duration-since-and-saturating-duration-since.md).
- Open when shifting a timestamp and overflow should return `None`, clamp to the limit or panic. [`SystemTime`: `checked_add`, `checked_sub`, `saturating_add`, `saturating_sub` and the `+` operator](adding-and-subtracting-a-duration.md).
- Open when a bound or conversion depends on which traits `SystemTime` implements. [Traits implemented by `SystemTime`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
