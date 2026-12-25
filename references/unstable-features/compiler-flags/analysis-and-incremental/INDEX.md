# Unstable flags: type checking, incremental builds, limits and tests

- Open when adding an attribute such as `#![feature(…)]` from the command line, restricting which features may be used, or moving a compiler limit. [`-Z` flags for input and limits: `shell-argfiles`, `allow-features`, `crate-attr`, `hint-msrv`, `min-recursion-limit`, `move-size-limit` and `tiny-const-eval-limit`](argument-files-crate-attributes-and-limits.md).
- Open when temporary files should go elsewhere, proc macro results should be cached, or error codes in the terminal should be links. [`-Z` flags for a run of the compiler: `temps-dir`, `cache-proc-macros`, `no-steal-thir` and `terminal-urls`](temporary-files-caches-and-terminal-links.md).
- Open when a nightly build passes `-Z report-time`: the `report-time` feature adds a possibility to report execution time of the tests generated via `libtest`. [`-Z report-time` compiler flag](report-time-flag.md).
- Open when a Unix program writes to a closed pipe and should be killed or get an error: how `SIGPIPE` is set before `main` and in child processes. [`-Z on-broken-pipe` compiler flag](on-broken-pipe-flag.md).
- Open when a nightly build needs a `-Z` flag for trait solving, borrow checking, incremental builds and testing, for example `-Z assert-incr-state`, `-Z next-solver` and `-Z unstable-options`. [Unstable compiler flags: trait solving, borrow checking, incremental builds and testing](analysis-and-incremental-flags.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
