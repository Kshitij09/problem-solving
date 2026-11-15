# problem-solving

Problems and small systems I build while preparing for interviews. Each top-level directory is
`<what>-<language>`:

| Directory | What |
|---|---|
| `leetcode-java8`, `leetcode-java17`, `leetcode-kotlin`, `leetcode-python` | LeetCode solutions |
| `codeforces-java8`, `codeforces-java17` | Codeforces solutions |
| `tuf-python` | takeUforward solutions; each `solution.py` checks itself against its `testcases.txt` |
| `systems-python` | Backend micro patterns (idempotency keys, ...), each with Docker Compose and SQL |

JVM solutions use the [leetcode-editor](https://github.com/shuzijun/leetcode-editor)
IntelliJ plugin. Python LeetCode solutions use the [leetgo](https://github.com/j178/leetgo) CLI
(see [LeetCode with leetgo](#leetcode-with-leetgo)).

## IDE setup

Open the repo root in IntelliJ IDEA. It's a plain IntelliJ (JPS) project: the modules are listed
in `.idea/modules.xml`, with one `.iml` per language module. There's no Gradle or Bazel.

| Module | Language level | Notes |
|---|---|---|
| `leetcode-java8`, `codeforces-java8` | Java 8 | JUnit 5 for `codeforces-java8` tests |
| `leetcode-java17`, `codeforces-java17` | Java 17 | |
| `leetcode-kotlin` | Kotlin (JVM 17) | `KotlinJavaRuntime` library |
| `leetcode-python`, `tuf-python`, `systems-python` | Python 3.14 | one uv project each |

The project JDK is `zulu-17`. The JUnit and Kotlin libraries are Maven-backed
(`.idea/libraries/`), and IntelliJ downloads them on first open.

To run a solution, use the gutter arrow on `main`. New files need no build edits.

## Python

Each Python directory (`leetcode-python`, `tuf-python`, `systems-python`) is its own
[uv](https://docs.astral.sh/uv/) project on Python 3.14, with its own `pyproject.toml`,
`uv.lock` and `.venv`. Run uv commands from inside the directory:

```bash
cd leetcode-python
uv sync          # create/refresh .venv
uv run pytest    # run this directory's tests
uv add --dev <package>
```

`leetcode-python` and `tuf-python` are standard library only, as in an interview (leetgo's
`leetgo_py` and `sortedcontainers` are there only for generated code). `systems-python` may use
third-party packages and Docker.

In IntelliJ, give each Python module its own uv interpreter (`<dir>/.venv`): Settings → Project
Structure → Modules → `<dir>`, or Add Interpreter → uv → existing environment. The modules expect
SDKs named `uv (<dir>)`, e.g. `uv (leetcode-python)`. Then right-click → Run on any `.py` file
gives you a normal interactive process, and pytest is the test runner.

## LeetCode with leetgo

Install: `go install github.com/j178/leetgo@v1.5.0` (and put `$(go env GOPATH)/bin` on `PATH`).
Log in to leetcode.com in your browser; leetgo reads the session cookies from it
(`leetcode-python/leetgo.yaml` → `leetcode.credentials`).

```bash
cd leetcode-python
leetgo pick 150            # 0150.evaluate-reverse-polish-notation/
                           #   solution.py, testcases.txt (examples), question.md
uv run pytest 0150.evaluate-reverse-polish-notation
leetgo submit last
```

- Write the solution between `# @lc code=begin` and `# @lc code=end`. **Only that part is
  submitted**; the `if __name__ == "__main__":` harness below it is for local runs.
- `testcases.txt` holds the examples. Add your own cases in the same `input:` / `output:` format.
  A case without an output is skipped locally.
- Each example becomes a pytest item (`case1`, `case2`, ...) via `leetcode-python/tools/pytest_leetgo.py`,
  so they show up individually in IntelliJ's test runner.
- The extra `submission` item reruns all examples using only the code inside the markers, plus
  `from typing import *`, `ListNode` and `TreeNode`. It fails if you rely on imports or helpers
  defined outside the markers. Put imports (`collections`, `heapq`, ...) inside the markers.
- Outputs are compared as JSON (floats within 1e-5). Top-level lists ignore order when the
  question says "in any order". For anything else (nested lists in any order, multiple valid
  answers), add a `judge.py` next to `solution.py`:
  ```python
  def judge(expected, actual) -> bool:
      return sorted(map(sorted, expected)) == sorted(map(sorted, actual))
  ```
- `leetgo test last -L` also works; it runs with `leetcode-python/.venv` and doesn't know about
  `judge.py`.

