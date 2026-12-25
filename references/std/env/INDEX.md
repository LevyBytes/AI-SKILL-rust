# `std::env` module

- Open when asking why functions such as `var` and `args` have a twin that ends in `_os`. [`std::env` module](env-module.md).
- Open when reading the command line, and an argument that is not valid Unicode must not panic. [`std::env`: `args` and `args_os`](args-and-args-os.md).
- Open when naming or storing the command line iterators, or using their length and reverse order. [`std::env`: `Args` and `ArgsOs` structs](args-and-args-os-structs.md).
- Open when reading one environment variable that may be missing or not valid Unicode. [`std::env`: `var` and `var_os`](var-and-var-os.md).
- Open when telling a missing variable (`NotPresent`) from one that is not valid Unicode (`NotUnicode`). [`std::env::VarError` enum](var-error-enum.md).
- Open when looping over the whole environment, and a value that is not valid Unicode must not panic. [`std::env`: `vars` and `vars_os`](vars-and-vars-os.md).
- Open when naming or storing the environment iterators, which hold a snapshot. [`std::env`: `Vars` and `VarsOs` structs](vars-and-vars-os-structs.md).
- Open when changing the program's own environment, which is unsafe while other threads run outside Windows. [`std::env::set_var` function](set-var-function.md).
- Open when deleting a variable from the program's own environment, which is unsafe while other threads run outside Windows. [`std::env::remove_var` function](remove-var-function.md).
- Open when a program must know the operating system, CPU or file name endings it was built for. [`std::env::consts` module](consts/INDEX.md).
- Open when searching the directories listed in `PATH`. [`std::env`: `split_paths` and the `SplitPaths` iterator](split-paths-function-and-iterator.md).
- Open when adding a directory to `PATH`, where a separator or quote inside a path is an error. [`std::env`: `join_paths` and `JoinPathsError`](join-paths-function-and-error.md).
- Open when reading or changing the working directory of the whole process. [`std::env`: `current_dir` and `set_current_dir`](current-dir-and-set-current-dir.md).
- Open when finding the user's home directory from `HOME`, `USERPROFILE` or the user database. [`std::env::home_dir` function](home-dir-function.md).
- Open when placing temporary files, where a shared directory and guessable names are a security risk. [`std::env::temp_dir` function](temp-dir-function.md).
- Open when a program must find its own executable or files next to it, and trusting that path can be a security risk. [`std::env::current_exe` function](current-exe-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
