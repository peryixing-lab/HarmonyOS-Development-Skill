#!/usr/bin/env python3
"""
静态校验脚本：检查 hmos-d2a-arkts-logic-completer 的 Reference 文件结构、
交叉引用一致性和代码示例中的 ArkTS 合规性。

用法：python validate_references.py

编辑 Reference 时请同步更新 INSTRUCTIONS.md 的组件索引和 FILES.md 的分发清单。
写作要求：
  1. API 必须可溯源——原文没有就不要发明，模型会直接照抄；
  2. 第 9 节速查只做第 5 节的压缩，禁止新增行；
  3. 语义冲突时以官方示例为准，引用示例行号作为依据；
  4. 任何改动 0 错 0 警；校验告警先改文档，不要轻易放宽规则；
  5. 关键词兜底词禁用 `interface` / `@State` / `import` 等高频词。
"""

import re
import sys
import json
from pathlib import Path
from typing import NamedTuple

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

SKILL_DIR = Path(__file__).resolve().parent.parent
REFS_DIR = SKILL_DIR / "references"
SKILL_MD = SKILL_DIR / "INSTRUCTIONS.md"
MANIFEST = SKILL_DIR / "FILES.md"
EVALS_JSON = SKILL_DIR / "evals" / "evals.json"

# ArkTS 五条硬红线的主题关键词:每条规则必须命中其中一个"强关键词",
# 视为该处文件包含了这条规则(允许两处文件用不同措辞)。
# 这里刻意避开 `interface` / `@State` 这类在任意 Reference 里都会频繁出现的
# 兜底词 —— 否则即便整段规则被误删,关键词也会"到处都命中",校验形同虚设。
ARKTS_RULE_THEMES: list[tuple[str, list[str]]] = [
    ("对象展开",     ["对象展开", "arkts-no-spread", r"\{\s*\.\.\."]),
    ("struct getter", ["get 访问器", "getter", r"\bget\s+\w+\s*\("]),
    ("箭头函数类型",  ["箭头函数", "显式类型", "类型标注"]),
    ("对象字面量",    ["对象字面量", "arkts-no-untyped-obj-literals",
                      "类型化对象字面量", "typed object literal"]),
    ("@State 联合",   ["联合字面量", "联合字符串", "union literal",
                      "arkts-no-state-enum", r"@State[^\n]{0,80}?'[^']+'\s*\|"]),
]

REQUIRED_SECTIONS = [
    "## 1. 功能定位",
    "## 2. 典型场景",
    "## 3. 状态声明",
    "## 4. 事件与交互逻辑",
    "## 5. 数据结构",
    "## 6. 联动说明",
    "## 7. 完整代码示例",
    "## 8. 反面示例",
    "## 9. API 速查",
]

# ArkTS 禁止语法的正则（用于正例代码块检测，排除注释和 ❌ 行）
ARKTS_FORBIDDEN = [
    # { ...identifier 才是真正的对象展开；{ ... } 是占位省略号，不算
    (r'\{\s*\.\.\.[a-zA-Z_]', "对象展开运算符 { ...obj }"),
    (r'\bget\s+\w+\s*\(', "struct getter（get xxx()）"),
    (r"@State\s+\w+\s*:\s*'[^']+'\s*\|", "@State 联合字面量类型"),
]


class Issue(NamedTuple):
    file: str
    level: str  # ERROR / WARN
    message: str


issues: list[Issue] = []


def add(file: str, level: str, msg: str):
    issues.append(Issue(file, level, msg))


# ── 1. Reference 文件模板合规 ──────────────────────────────
def check_template_compliance():
    for md in sorted(REFS_DIR.glob("*.md")):
        content = md.read_text(encoding="utf-8")
        name = md.name

        for section in REQUIRED_SECTIONS:
            if section not in content:
                add(name, "ERROR", f"缺少标准章节：{section}")

        bad_markers = content.count("❌")
        if bad_markers < 2:
            add(name, "WARN", f"反面示例中 ❌ 标记只有 {bad_markers} 个，建议至少 2 个")


# ── 2. 组件分类索引和数量声明 ───────────────────────────
def check_index_alignment():
    content = SKILL_MD.read_text(encoding="utf-8")
    index = content.partition("## 组件参考索引")[2].split("\n## ", 1)[0]
    actual = {f.name for f in REFS_DIR.glob("*.md")}
    linked = set()
    hds = 0
    category = ""
    for line in index.splitlines():
        if line.startswith("### "):
            category = line[4:]
        if not line.startswith("|"):
            continue
        for label, target in re.findall(r'\[references/([\w-]+\.md)\]\(([^)]+)\)', line):
            if target != f"references/{label}" or label in linked or not category:
                add("INSTRUCTIONS.md", "ERROR", f"组件索引路径错误、重复或缺少分类：{line}")
            linked.add(label)
            if category.startswith("HDS 组件"):
                hds += 1

    for name in sorted(actual - linked):
        add("INSTRUCTIONS.md", "ERROR", f"文件 {name} 存在但未出现在组件索引中")
    for name in sorted(linked - actual):
        add("INSTRUCTIONS.md", "ERROR", f"组件索引引用了 {name} 但文件不存在")

    for pattern, label, count in [
        (r'(\d+)\s*个\s*(?:高频\s*)?组件', "组件", len(actual)),
        (r'(\d+)\s*个\s*HDS 组件', "HDS 组件", hds),
    ]:
        claims = re.findall(pattern, content)
        if not claims or any(int(n) != count for n in claims):
            add("INSTRUCTIONS.md", "ERROR", f"{label}数量声明 {claims} 与实际数量 {count} 不符")


# ── 3. 分发清单与实际文件对齐，包括 patterns/ ─────────────
def check_manifest():
    listed = set()
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        path = line.strip()
        if not path or path.startswith("#"):
            continue
        if path in listed or not (SKILL_DIR / path).is_file():
            add("FILES.md", "ERROR", f"清单条目重复或文件不存在：{path}")
        listed.add(path)

    required = [SKILL_MD, EVALS_JSON, Path(__file__).resolve(), *REFS_DIR.rglob("*.md")]
    for path in required:
        name = path.relative_to(SKILL_DIR).as_posix()
        if name not in listed:
            add("FILES.md", "ERROR", f"分发清单遗漏 {name}")


# ── 4. 正例代码中的 ArkTS 合规检查 ──────────────────────────
def check_arkts_compliance():
    for md in sorted(REFS_DIR.glob("*.md")):
        content = md.read_text(encoding="utf-8")
        name = md.name

        in_code_block = False
        in_bad_example = False
        for i, line in enumerate(content.split("\n"), 1):
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
                continue

            if not in_code_block:
                # §8 反面示例区域跨越多个代码块，只能由 H2 标题退出。
                # 注意：`### ❌ xxx` 是 H3 小标题，仍在反例区内，不应退出。
                if line.startswith("## ") and "反面示例" not in line and "## 8." not in line:
                    in_bad_example = False
                if "## 8." in line or "反面示例" in line:
                    in_bad_example = True
                continue

            # 跳过反面示例区域和 ❌ 注释行
            if in_bad_example:
                continue
            if "❌" in line or line.strip().startswith("//"):
                continue

            for pattern, desc in ARKTS_FORBIDDEN:
                if re.search(pattern, line):
                    add(name, "WARN", f"第 {i} 行正例代码疑似包含禁止语法 [{desc}]：{line.strip()[:80]}")


# ── 5. 完整代码示例必须包含 @Entry 代码块 ─────────────────
def check_entry_example():
    """每份 Reference 的 `## 7. 完整代码示例` 段落必须至少包含一个 @Entry struct。

    防止 Reference 偷懒只写片段、没给可直接运行的完整示例。
    """
    for md in sorted(REFS_DIR.glob("*.md")):
        content = md.read_text(encoding="utf-8")
        name = md.name

        # 截取 "## 7. 完整代码示例" ~ 下一个 H2 之间
        m = re.search(r"## 7\.\s*完整代码示例\b(.*?)(?=\n##\s|\Z)", content, re.DOTALL)
        if not m:
            continue  # 缺章节本身由 check_template_compliance 负责
        section = m.group(1)
        if "@Entry" not in section:
            add(name, "WARN", "完整代码示例中缺少 @Entry struct，建议给出可直接运行的入口组件")


# ── 6. API 速查表至少 3 行数据 ─────────────────────────
def check_api_table_size():
    """`## 9. API 速查` 里的表格数据行 ≥ 3 行，避免草率表格。"""
    for md in sorted(REFS_DIR.glob("*.md")):
        content = md.read_text(encoding="utf-8")
        name = md.name

        m = re.search(r"## 9\.\s*API 速查\b(.*?)(?=\n##\s|\Z)", content, re.DOTALL)
        if not m:
            continue
        section = m.group(1)

        # 匹配 markdown 表格数据行:以 | 开头、不是分隔行 (---|---) 或表头行
        data_rows = 0
        seen_separator = False
        for line in section.split("\n"):
            stripped = line.strip()
            if not stripped.startswith("|"):
                continue
            if re.match(r"^\|\s*[-:]+\s*(\|\s*[-:]+\s*)+\|?\s*$", stripped):
                seen_separator = True
                continue
            if seen_separator:
                data_rows += 1

        if data_rows < 3:
            add(name, "WARN", f"API 速查表只有 {data_rows} 行数据，建议 ≥ 3 行")


# ── 7. 交叉引用:文中指向的其他 Reference 必须存在 ────────
def check_cross_refs():
    """文档中以 [Xxx](Xxx.md) 形式引用到同目录其他 Reference 时,目标必须存在。"""
    actual = {f.name for f in REFS_DIR.glob("*.md")}
    for md in sorted(REFS_DIR.glob("*.md")):
        content = md.read_text(encoding="utf-8")
        name = md.name
        # 相对路径的 md 链接:不带 ./ 或 ../ 前缀,纯文件名
        for m in re.finditer(r"\]\(([^)/#\s]+\.md)(?:#[^)]+)?\)", content):
            target = m.group(1)
            if target == name:
                continue
            if target not in actual:
                add(name, "WARN", f"交叉引用 [{target}] 指向的文件在 references/ 下不存在")


# ── 8. 指令与评测断言必须覆盖相同的五条 ArkTS 规则 ─────────
def check_arkts_rules_sync(data):
    content = SKILL_MD.read_text(encoding="utf-8")
    texts = {
        "INSTRUCTIONS.md": content.partition("## ArkTS 语法限制")[2].split("\n## ", 1)[0],
        "evals.json": "\n".join(
            assertion["text"]
            for case in data["evals"]
            for assertion in case.get("assertions", [])
            if assertion.get("type") == "arkts_compliance"
        ),
    }
    for rule_name, keywords in ARKTS_RULE_THEMES:
        patterns = [re.compile(kw) for kw in keywords]
        for label, content in texts.items():
            if not any(p.search(content) for p in patterns):
                add(label, "ERROR",
                    f"ArkTS 规则『{rule_name}』缺失(未命中任一关键词:{' / '.join(keywords)})")


# 出现在 INSTRUCTIONS.md 索引表里、但本质是 ArkTS 语法原语/枚举/类型的词,
# 不需要独立 Reference
ARKTS_PRIMITIVES: set[str] = {
    "ForEach", "LazyForEach",           # 列表循环
    "ArkTS", "TypeScript",              # 语言
    "AppStorage", "LocalStorage",       # V1 状态容器(非 UI 组件)
    "AppStorageV2", "PersistenceV2",    # V2 状态容器(非 UI 组件)
    "LengthMetrics",                    # 类型
    "Record",                           # TypeScript 内置类型
    "IMonitor",                         # V2 状态管理回调参数类型
    "NavPathStack",                     # Navigation 的路由栈类,收编到 Navigation 下方
    "FormErrors",                       # 表单校验示例中常出现的 interface 名
}

# 父组件收编的子组件/样式类 —— 出现在 eval 里时应落到父组件 Reference。
# 只在"父 Reference 已经存在"时才收编,否则无法触发真正的缺失告警。
#
CHILD_TO_PARENT: dict[str, str] = {
    "ListItem":          "List",
    "ListItemGroup":     "List",
    "MenuItem":          "Menu",
    "MenuItemGroup":     "Menu",
    "SwiperIndicator":   "Swiper",
}


# ── 9. evals.json 考到的组件都能在 references/ 解析到 ───
def check_evals_coverage(data):
    """evals.json 里提到的组件,都必须能解析到 references/ 下某份 Reference。

    只对"INSTRUCTIONS.md 组件索引表里用反引号明确列出的组件"判 ERROR,这样能避免
    把 ForEach / LongPress 等语法/枚举误判成组件。子组件(ListItem / MenuItem 等)
    自动回落到父组件 Reference。
    """
    skill_content = SKILL_MD.read_text(encoding="utf-8")
    reference_names = {f.stem for f in REFS_DIR.glob("*.md")}

    # 只有在 INSTRUCTIONS.md 的组件索引表里用反引号标出、且不是 ArkTS 原语的才算组件
    indexed_components = set(re.findall(r"`([A-Z][a-zA-Z]+)`", skill_content))
    indexed_components -= ARKTS_PRIMITIVES

    # 覆盖三类名字:
    #   1) 单词根(Swiper / Toggle / List)
    #   2) 标准驼峰(TextInput / TabContent / HdsNavigation)
    #   3) 带全大写后缀或中段(MultiWindowEntryInAPP / IoT)
    # `[A-Z]+(?=[A-Z][a-z]|\b)` 段专门吃连续大写,后面只能跟"新驼峰段"或词尾,
    # 避免把普通常量拆错。
    component_pattern = re.compile(
        r"\b([A-Z][a-z]+(?:[A-Z][a-z]*|[A-Z]+(?=[A-Z][a-z]|\b))*)\b"
    )

    for ev in data.get("evals", []):
        eid = ev.get("id", "?")
        parts: list[str] = [ev.get("prompt", ""), ev.get("expected_output", "")]
        for a in ev.get("assertions", []):
            parts.append(a.get("text", ""))
        text = "\n".join(parts)

        # 抽出所有 PascalCase 词,再按"子 -> 父"收编
        mentioned: set[str] = set()
        for m in component_pattern.finditer(text):
            word = m.group(1)
            mentioned.add(CHILD_TO_PARENT.get(word, word))

        # 对这次用例里确实提到的组件,逐个验证
        for name in sorted(mentioned):
            if name not in indexed_components:
                continue  # 不在 INSTRUCTIONS.md 索引里,视为非组件(枚举/原语/样式类)
            if name in reference_names:
                continue
            add("evals.json", "ERROR",
                f"用例 {eid} 涉及组件 `{name}` 但 references/{name}.md 不存在")


# ── 运行 ──────────────────────────────────────────────────
def main():
    print("=" * 60)
    print("hmos-d2a-arkts-logic-completer 静态校验")
    print("=" * 60)

    actual_count = len(list(REFS_DIR.glob("*.md")))
    print(f"\nReference 文件数量：{actual_count}")
    print(f"指令文件路径：{SKILL_MD}")
    print()

    for path in (SKILL_MD, MANIFEST, EVALS_JSON):
        if not path.is_file():
            print(f"ERROR: 缺少校验文件 {path}", file=sys.stderr)
            return 1
    try:
        data = json.loads(EVALS_JSON.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        print(f"ERROR: {EVALS_JSON}: {error}", file=sys.stderr)
        return 1

    check_template_compliance()
    check_index_alignment()
    check_manifest()
    check_arkts_compliance()
    check_entry_example()
    check_api_table_size()
    check_cross_refs()
    check_arkts_rules_sync(data)
    check_evals_coverage(data)

    errors = [i for i in issues if i.level == "ERROR"]
    warns = [i for i in issues if i.level == "WARN"]

    if not issues:
        print("✅ 全部通过，未发现问题！\n")
        return 0

    if errors:
        print(f"❌ 发现 {len(errors)} 个错误：\n")
        for iss in errors:
            print(f"  ERROR  [{iss.file}] {iss.message}")

    if warns:
        print(f"\n⚠️  发现 {len(warns)} 个警告：\n")
        for iss in warns:
            print(f"  WARN   [{iss.file}] {iss.message}")

    print(f"\n总计：{len(errors)} 错误，{len(warns)} 警告")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
