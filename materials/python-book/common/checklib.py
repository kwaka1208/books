"""各回のチェック（check.py）が共通で使う部品。check.py と同じフォルダに置きます。

学生がこのファイルを直す必要はありません。
"""
import argparse
import ast
import base64
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

TIMEOUT = 10
MAX_OUTPUT = 200_000
TOO_LONG = f"{TIMEOUT}秒たっても終わりませんでした。止まらないくり返しになっていませんか？"
TOO_MUCH = "表示が多すぎるので、途中で止めました。止まらないくり返しになっていませんか？"
READ_ERROR = "エラーで止まりました。最後の行と、line の数字を見て直しましょう。"
NO_MORE_INPUT = "@@NO_MORE_INPUT@@"

# input() に、決めた答えを順に返す。画面には「質問 + 答え」を1行で出し、ターミナルで打ったときと同じに見せる
LAUNCHER = f'''
import builtins, runpy, sys
path, answers = sys.argv[1], iter(sys.argv[2:])
def scripted_input(prompt=""):
    try:
        answer = next(answers)
    except StopIteration:
        print(prompt, flush=True)
        sys.stderr.write("{NO_MORE_INPUT}\\n")
        raise SystemExit(3)
    print(f"{{prompt}}{{answer}}")
    return answer
builtins.input = scripted_input
sys.argv = [path]
runpy.run_path(path, run_name="__main__")
'''

# 関数・import・値だけの代入を取り出して読み込み、決めた式の結果を1行ずつ出す
CALLER = '''
import ast, builtins, sys
path, expressions = sys.argv[1], sys.argv[2:]
def no_input(prompt=""):
    raise RuntimeError("チェックの途中で input が呼ばれました。関数の中では input を使わずに、引数で受け取りましょう。")
builtins.input = no_input
tree = ast.parse(open(path, encoding="utf-8").read(), path)
def plain(node):
    if isinstance(node, (ast.FunctionDef, ast.Import, ast.ImportFrom)):
        return True
    return (isinstance(node, ast.Assign) and all(isinstance(target, ast.Name) for target in node.targets)
            and not any(isinstance(n, ast.Call) for n in ast.walk(node.value)))
tree.body = [node for node in tree.body if plain(node)]
space = {"__name__": "checked"}
exec(compile(tree, path, "exec"), space)
for expression in expressions:
    print(repr(eval(expression, space)))
'''


class Stop(Exception):
    """チェックを止める。メッセージは、そのまま学生に見せる。"""


def environment():
    return dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8", NO_COLOR="1", MPLBACKEND="Agg")


def tidy(error):
    """エラーメッセージから、チェックのしくみ（runpy など）の行を除く。"""
    kept, skipping = [], False
    for line in error.strip("\n").splitlines():
        if line.startswith('  File "'):
            name = line.split('"')[1]
            skipping = name.startswith("<") or Path(name).name in ("runpy.py", "checklib.py")
        elif not line.startswith("    "):
            skipping = False
        if not skipping:
            kept.append(line)
    # 文法のエラーは、直接動かしたときには Traceback の行が出ない。見た目をそろえる
    frames = [line for line in kept if line.startswith('  File "')]
    if kept and kept[0].startswith("Traceback") and len(frames) == 1 and kept[-1].split(":")[0] in (
            "SyntaxError", "IndentationError", "TabError"):
        kept = kept[1:]
    return "\n".join(kept)


def execute(command, cwd):
    """コマンドを動かして、(画面に出た行, 終了コード, エラー出力) を返す。

    止まらないくり返しで表示が増え続けても困らないよう、時間と表示の量に上限を設ける。
    """
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        process = subprocess.Popen(command, cwd=cwd, env=environment(), stdin=subprocess.DEVNULL,
                                   stdout=out, stderr=err)
        started = time.monotonic()
        while process.poll() is None:
            if out.tell() > MAX_OUTPUT or time.monotonic() - started > TIMEOUT:
                process.kill()
                process.wait()
                raise Stop(TOO_MUCH if out.tell() > MAX_OUTPUT else TOO_LONG)
            time.sleep(0.02)
        out.seek(0)
        err.seek(0)
        stdout = out.read().decode("utf-8", "replace")
        stderr = err.read().decode("utf-8", "replace")
    lines = [line.rstrip() for line in stdout.splitlines()]
    while lines and not lines[-1]:
        lines.pop()
    return lines, process.returncode, stderr


def spell(inputs):
    """入力の並びを、読める形にする。何も打たない入力は「Enter だけ」と書く。"""
    return ", ".join(answer if answer else "（Enter だけ）" for answer in inputs) or "なし"


def typed(answer):
    """「○○と入力したとき」の言い方。"""
    return f"「{answer}」と入力したとき" if answer else "何も打たずに Enter を押したとき"


def show(lines, inputs=None):
    title = "--- 画面に出たもの ---" if inputs is None else f"--- 画面に出たもの（入力: {spell(inputs)}） ---"
    print(title, *lines, "-" * 22, sep="\n")


def run(path, inputs=None, quiet=False, need_output=True):
    """プログラムを動かして、画面に出た行を返す。エラーで止まったら Stop を投げる。

    inputs を渡すと、input() に順に答える。
    """
    path = Path(path)
    if inputs is None:
        command = [sys.executable, path.name]
    else:
        command = [sys.executable, "-c", LAUNCHER, path.name, *inputs]
    lines, code, error = execute(command, path.parent)
    if lines and not quiet:
        show(lines, inputs)
    if NO_MORE_INPUT in error:
        raise Stop(f"決めた入力（{spell(inputs)}）を使い切っても、まだ入力を待っています。\n"
                   "入力を待つ回数が多すぎないか、くり返しが終わる条件を見直しましょう。")
    if code:
        raise Stop(f"{tidy(error)}\n\n{READ_ERROR}")
    if need_output and not lines:
        raise Stop("まだ何も表示されていません。print を書いて、ファイルを保存しましたか？")
    return lines


def call(path, *expressions):
    """ファイルの関数を読み込み、式を順に計算した結果（repr の文字列）を返す。"""
    path = Path(path)
    lines, code, error = execute([sys.executable, "-c", CALLER, path.name, *expressions], path.parent)
    if code:
        raise Stop(f"{tidy(error)}\n\n関数を呼び出したところで止まりました。{READ_ERROR}")
    return lines


def tree(path):
    try:
        return ast.parse(Path(path).read_text(encoding="utf-8"))
    except SyntaxError:
        run(path)  # Python が出すエラーをそのまま見せる
        raise


def has(path, kind):
    """プログラムの中に、決めた種類の文（ast.For など）があるか。"""
    return any(isinstance(node, kind) for node in ast.walk(tree(path)))


def calls(path, name):
    """関数 name を呼んでいる場所の数。"""
    return sum(1 for node in ast.walk(tree(path)) if isinstance(node, ast.Call)
               and getattr(node.func, "id", getattr(node.func, "attr", None)) == name)


def outside_functions(path, kind):
    """関数の外（def の中ではないところ）に、決めた種類の文があるか。"""
    def walk(nodes):
        for node in nodes:
            if isinstance(node, ast.FunctionDef):
                continue
            if isinstance(node, kind):
                return True
            if walk(ast.iter_child_nodes(node)):
                return True
        return False
    return walk(tree(path).body)


def functions(path):
    return {node.name: node for node in tree(path).body if isinstance(node, ast.FunctionDef)}


def need_functions(path, *names):
    found = functions(path)
    for name in names:
        if name not in found:
            raise Stop(f"関数 {name} が見つかりません。def {name}(...): の形で作りましょう。")
    return found


def variant(path, inputs=None, **values):
    """プログラムの中の代入（例: today = "curry"）を別の値に置き換えて動かし、画面に出た行を返す。

    変数を使って書けているかを確かめるのに使う。
    """
    path = Path(path)
    source = path.read_text(encoding="utf-8").splitlines()
    for name, value in values.items():
        spots = [node for node in tree(path).body if isinstance(node, ast.Assign)
                 and len(node.targets) == 1 and getattr(node.targets[0], "id", None) == name]
        if not spots:
            raise Stop(f"変数 {name} が見つかりません。{name} = ... の行は消さずに残しましょう。")
        node = spots[0]
        source[node.lineno - 1:node.end_lineno] = [f"{name} = {value!r}"] + [""] * (node.end_lineno - node.lineno)
    copy = path.with_name(f"_check_{path.name}")
    copy.write_text("\n".join(source) + "\n", encoding="utf-8")
    try:
        return run(copy, inputs, quiet=True)
    except Stop as stop:
        raise Stop(f"{name} の値を変えて動かしたら、止まりました。\n{stop}")
    finally:
        copy.unlink()


def follows(path, expected, inputs=None, **values):
    """変数の値を変えて動かしても、表示が expected になるか。ならなければ理由を返す。"""
    problem = compare(expected, variant(path, inputs, **values))
    if problem:
        change = "、".join(f"{name} を {value!r}" for name, value in values.items())
        return (f"{change} に変えて動かすと、表示が合いません。変数を使わずに、文字を直接書いていませんか？\n"
                + problem)
    return ""


def broken(path, name, code):
    """関数 name を code（壊した関数）に置きかえて動かし、エラー出力を返す。止まらずに終わったら空の文字列。

    テストが、壊れた関数を見つけられるかを確かめるのに使う。
    """
    path = Path(path)
    node = need_functions(path, name)[name]
    source = path.read_text(encoding="utf-8").splitlines()
    start = node.lineno - 1 - len(node.decorator_list)
    source[start:node.end_lineno] = code.strip("\n").splitlines()
    copy = path.with_name(f"_check_{path.name}")
    copy.write_text("\n".join(source) + "\n", encoding="utf-8")
    try:
        lines, code, error = execute([sys.executable, copy.name], path.parent)
    finally:
        copy.unlink()
    return tidy(error) if code else ""


def compare(expected, actual):
    """期待した行と実際の行を比べ、最初に違ったところを説明する。同じなら空の文字列。"""
    for number, want in enumerate(expected, 1):
        got = actual[number - 1] if number <= len(actual) else None
        if got == want:
            continue
        if got is None:
            return f"{number}行目が表示されていません。\n  期待した行: {want}"
        at = next((i for i, (a, b) in enumerate(zip(want, got)) if a != b), min(len(want), len(got)))
        return (f"{number}行目が違います。\n  期待した行: {want}\n  実際の行  : {got}\n"
                f"  左から{at + 1}文字目を見比べてみましょう。")
    if len(actual) > len(expected):
        return f"行が多すぎます。{len(expected)}行だけ表示してください。\n  余分な行: {actual[len(expected)]}"
    return ""


def in_order(expected, actual):
    """期待した行が、間にほかの行をはさんでもよいので、この順に出ているか。"""
    rest = iter(actual)
    for want in expected:
        if not any(got == want for got in rest):
            return f"次の行が表示されていないか、順番が違います。\n  期待した行: {want}"
    return ""


def check(stage, path, judge, words, thanks):
    """1つのステージをチェックして、合格なら合言葉を表示する。"""
    path = Path(path)
    if not path.exists():
        print(f"{path.name} が見つかりません。check.py と同じフォルダに保存してください。")
        return False
    try:
        problem = judge(stage, path)
    except Stop as stop:
        print(stop)
        return False
    if problem:
        print("あと少し。" + problem)
        return False
    print(f"ステージ{stage} 合格！\n\n{thanks[stage]}\n")
    print(f"合言葉: {base64.b64decode(words[stage]).decode()}")
    return True


def main(title, check_stage, stages):
    parser = argparse.ArgumentParser(description=title)
    parser.add_argument("--stage", type=int, choices=stages, required=True, help="ステージの番号")
    sys.exit(0 if check_stage(parser.parse_args().stage) else 1)
