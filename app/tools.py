"""第3回: エージェントに持たせるツール。

ここに書いた関数の docstring と型ヒントが、そのままモデルへの「ツールの説明文」になる。
説明文を書き換えると、モデルがツールを使うかどうか・どんな引数で呼ぶかが変わる。
"""

import json
import random
from datetime import datetime
from functools import cache
from pathlib import Path

from app.config import api_error_message

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
LEARNING_LOG_DIR = Path(__file__).resolve().parent.parent / "learning_log"
MAX_RESULTS = 3


@cache
def load_glossary() -> list[dict]:
    with open(DATA_DIR / "glossary.json", encoding="utf-8") as f:
        return json.load(f)["terms"]


def _normalize(text: str) -> str:
    return text.casefold().replace(" ", "").replace("　", "")


def _names(entry: dict) -> list[str]:
    return [_normalize(entry["term"]), _normalize(entry["id"])] + [
        _normalize(a) for a in entry["aliases"]
    ]


def search_glossary(query: str) -> str:
    """講座の用語集から用語を検索し、定義と、どの回で扱うかを返す。

    AIエンジニアリングの用語や、この講座（AIE2026）に固有の言葉について
    答える前に使うこと。query には調べたい用語を1つだけ入れる（例: "LoRA"）。
    """
    q = _normalize(query)
    if not q:
        return "検索語が空です。調べたい用語を1つ指定してください。"
    glossary = load_glossary()

    exact = [e for e in glossary if q in _names(e)]
    # 「r」のような短い別名が何にでも当たらないよう、名前側が短いものは除く
    partial = [
        e for e in glossary
        if e not in exact and any(q in n or (len(n) >= 3 and n in q) for n in _names(e))
    ]
    in_definition = [
        e for e in glossary
        if e not in exact and e not in partial and q in _normalize(e["definition"])
    ]
    hits = (exact + partial + in_definition)[:MAX_RESULTS]

    if not hits:
        return f"用語集に「{query}」は見つかりませんでした。"
    return json.dumps(
        [
            {
                "term": e["term"],
                "lecture": e["lecture"],
                "definition": e["definition"],
                "related": e["related"],
            }
            for e in hits
        ],
        ensure_ascii=False,
    )


def get_lecture_summary(lecture: int) -> str:
    """指定した回（1始まりの整数）の講義の要点を返す。

    「第3回では何を学ぶ？」のように、回の内容や関係を聞かれたときに使う。
    """
    path = DATA_DIR / "lectures" / f"{lecture:02d}.md"
    if not path.exists():
        available = sorted(p.stem for p in (DATA_DIR / "lectures").glob("*.md"))
        return f"第{lecture}回の要点はまだありません。用意されている回: {', '.join(available)}"
    return path.read_text(encoding="utf-8")


def make_quiz(lecture: int, count: int = 3) -> str:
    """指定した回と問題数に対する確認クイズを作成します。

    lecture は利用可能な講義回、count は1以上5以下の整数です。
    範囲外の値が指定された場合は、利用可能な値を示したメッセージを返します。
    """
    available = sorted(
        int(path.stem)
        for path in (DATA_DIR / "lectures").glob("*.md")
        if path.stem.isdigit()
    )

    if lecture not in available:
        return (
            f"第{lecture}回のクイズは作れません。"
            f"利用可能なのは第{', '.join(map(str, available))}回です。"
        )
    if not 1 <= count <= 5:
        return "問題数は1以上5以下で指定してください。"

    summary = get_lecture_summary(lecture)
    return (
        f"第{lecture}回の内容をもとに、理解度確認クイズを{count}問作ってください。\n"
        f"各問題には解答と簡単な解説を付けてください。\n\n"
        f"講義要点:\n{summary}"
    )


def search_materials(query: str) -> str:
    """第1〜3回の本講義資料を検索し、関連ページの本文・タイトル・ページ番号を返す。

    queryに調べたい内容を指定する。
    """
    from google.genai.errors import APIError
    import sqlite3
    from app.retrieval import search

    try:
        return json.dumps({"results": search(query)}, ensure_ascii=False)
    except (ValueError, FileNotFoundError, sqlite3.Error) as e:
        return json.dumps({"error": str(e), "results": []}, ensure_ascii=False)
    except APIError as e:
        return json.dumps({"error": api_error_message(e.code), "results": []}, ensure_ascii=False)


def browse_tree(node_id: str | None = None) -> str:
    """目次とページの先頭文を返す。ページIDを指定すると全文を返す。

    最初はnode_idを省略する。続いて返されたIDを指定して目次をたどる。
    """
    from app.retrieval import browse_tree as browse

    try:
        return json.dumps(browse(node_id), ensure_ascii=False)
    except (ValueError, OSError) as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)


def search_graph(query: str) -> str:
    """資料を検索し、前後ページ・共通用語をたどって関連ページの本文と引用情報を返す。

    queryに調べたい内容を指定する。
    """
    import sqlite3
    from google.genai.errors import APIError
    from app.retrieval import search_graph as search

    try:
        return json.dumps(search(query), ensure_ascii=False)
    except (ValueError, OSError, sqlite3.Error) as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)
    except APIError as e:
        return json.dumps({"error": api_error_message(e.code)}, ensure_ascii=False)

def make_quiz(lecture: int) -> str:
    """指定した回の用語から1つを選び、確認問題と答えをJSONで返す。

    問題は用語の定義を示し、用語名を答えてもらう形式。
    「第2回の確認問題を出して」のように、
    復習用の問題を求められたときに使う。
    """
    # 1. load_glossary() から lecture が一致する用語を集める
    terms = [term for term in load_glossary() if term["lecture"] == lecture]
    if not terms:
        available = sorted({term["lecture"] for term in load_glossary()})
        return (
            f"第{lecture}回の用語が見つかりません。"
            f"用語集にある回: {', '.join(map(str, available))}"
        )

    # 2. 1 つ選ぶ（random.choice）
    term = random.choice(terms)

    # 3. 問題と答えを文字列で返す（json.dumps など）
    return json.dumps(
        {
            "question": f"次の説明に当てはまる用語は何ですか？\n{term['definition']}",
            "answer": term["term"],
        },
        ensure_ascii=False,
    )


def save_learning_log(topic: str, note: str) -> str:
    """学習の記録を learning_log/ に保存する。

    保存前に利用者の確認が必要な操作。学習記録の保存を頼まれたときに使う。
    """
    LEARNING_LOG_DIR.mkdir(parents=True, exist_ok=True)
    filename = datetime.now().strftime("%Y%m%d_%H%M%S_%f.json")
    path = LEARNING_LOG_DIR / filename
    with path.open("x", encoding="utf-8") as f:
        json.dump({"topic": topic, "note": note}, f, ensure_ascii=False, indent=2)
    return f"学習記録を保存しました: {path.name}"
