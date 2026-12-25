# `std::process::Command` struct and its methods

- Open when a program should be run with chosen arguments, or one builder used to start it several times. [`std::process::Command` struct](command-struct.md).
- Open when asking how a program is found on `PATH`, what a relative program path means, or which defaults a new command has. [`Command`: `new`](new.md).
- Open when passing one argument to a program, and quoting, spaces or shell syntax do not behave as expected. [`Command`: `arg`](arg.md).
- Open when passing a list or iterator of arguments to a program. [`Command`: `args`](args.md).
- Open when a child needs one or several environment variables set. [`Command`: `env` and `envs`](env-and-envs.md).
- Open when a child must not inherit one environment variable. [`Command`: `env_remove`](env-remove.md).
- Open when a child must start with an empty environment, or a prepared command must be checked for that. [`Command`: `env_clear` and `get_env_clear`](env-clear-and-get-env-clear.md).
- Open when a child must run in another directory, or a prepared command's directory must be read. [`Command`: `current_dir` and `get_current_dir`](current-dir-and-get-current-dir.md).
- Open when a child's standard streams should be piped, inherited, redirected to a file or discarded. [`Command`: `stdin`, `stdout` and `stderr`](stdin-stdout-and-stderr.md).
- Open when a program should run while the parent goes on. [`Command`: `spawn`](spawn.md).
- Open when a program should run to its end and its printed text be captured. [`Command`: `output`](output.md).
- Open when a program should run to its end with its output going to the terminal, and only success matters. [`Command`: `status`](status.md).
- Open when a prepared command must be logged or tested for its program and arguments. [`Command`: `get_program` and `get_args`](get-program-and-get-args.md).
- Open when a prepared command must be checked for the variables it sets, or for the full environment the child will see. [`Command`: `get_envs` and `get_resolved_envs`](get-envs-and-get-resolved-envs.md).
- Open when a command is printed with `{:?}` for a log, and the text looks like a shell line but is not escaped for one. [`Command`: its `Debug` output](debug-formatting.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
