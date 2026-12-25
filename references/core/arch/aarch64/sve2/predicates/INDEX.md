# SVE2: loop predicates that count down or avoid aliasing

- Open when SVE2 code counts down and activates the lanes whose index stays over the end, from `i32`, `i64`, `u32` or `u64` counters. [SVE2: loop predicates above a limit with `svwhilegt`](svwhilegt.md).
- Open when SVE2 code counts down and activates the lanes whose index does not fall below an inclusive end, from `i32`, `i64`, `u32` or `u64` counters. [SVE2: loop predicates down to and including a limit with `svwhilege`](svwhilege.md).
- Open when SVE2 code vectorizes a loop over two pointers that may overlap and later reads what it stored. [SVE2: lanes free of read-after-write conflicts with `svwhilerw`](svwhilerw.md).
- Open when SVE2 code vectorizes a loop over two pointers that may overlap and must not overwrite values it has yet to read. [SVE2: lanes free of write-after-read conflicts with `svwhilewr`](svwhilewr.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
