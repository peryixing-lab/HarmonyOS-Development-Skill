"""Run the skill package checks without network access, a device or an SDK."""
import hashlib
import html
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / "references"
KNOWLEDGE = REFS / "openharmony-knowledge"
IMMERSIVE = REFS / "immersive-light-effect-development"
LOGIC = REFS / "design-to-arkui/references/capabilities/hmos-d2a-arkts-logic-completer"


def package_files():
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in {".git", ".venv", "node_modules", "__pycache__"})
        for name in sorted(files):
            yield Path(folder) / name


def prose(path):
    """Ignore fenced examples when checking headings and inline links."""
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if fence:
            if line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
        elif match := re.match(r"^\s*(`{3,}|~{3,})", line):
            fence = match[1]
        else:
            yield number, line


def anchors(path):
    # SDK headings include <sup>9+</sup>, escaped generics and repeated overloads.
    names = set()
    for _, line in prose(path):
        match = re.match(r"^#{1,6}\s+(.+)", line)
        if not match:
            continue
        title = html.unescape(re.sub(r"</?sup>", "", match[1].strip())).lower()
        slug = re.sub(r"[^\w -]", "", title).replace(" ", "-")
        name = slug
        suffix = 1
        while name in names:
            name = f"{slug}-{suffix}"
            suffix += 1
        names.add(name)
    return names


def knowledge(*args):
    return json.loads(subprocess.check_output(
        ["node", ROOT / "scripts/knowledge.mjs", *args], cwd=ROOT
    ))


class PackageChecks(unittest.TestCase):
    def test_syntax(self):
        for path in package_files():
            with self.subTest(file=path.relative_to(ROOT)):
                if path.suffix == ".py":
                    compile(path.read_bytes(), str(path), "exec")
                elif path.suffix == ".json":
                    json.loads(path.read_bytes())
                elif path.suffix in (".mjs", ".js"):
                    subprocess.run(["node", "--check", path], check=True)
                elif path.suffix == ".sh":
                    subprocess.run(["bash", "-n", path], check=True)

    def test_guides(self):
        subprocess.run(["bash", "scripts/validate-skill.sh"],
                       cwd=REFS / "harmonyos-development-handbook", check=True)
        subprocess.run([sys.executable, "-B", "evals/validate_references.py"],
                       cwd=LOGIC, check=True)

    def test_markdown_links(self):
        links = re.compile(r'''\]\(([^\s)]+)(?:\s+"[^"]*")?\)|(?:href|src)=["']([^"']+)["']''')
        docs = {p: anchors(p) for p in package_files() if p.suffix == ".md"}
        for path in (ROOT / "README.md", ROOT / "README.en.md", ROOT / "SKILL.md"):
            self.assertIn(path, docs)
        for path in docs:
            for number, line in prose(path):
                for md, attribute in links.findall(line):
                    url = urlsplit(md or attribute)
                    if url.scheme or url.netloc:
                        continue
                    where = f"{path.relative_to(ROOT)}:{number} → {md or attribute}"
                    target = (path.parent / unquote(url.path)).resolve() if url.path else path
                    with self.subTest(link=where):
                        self.assertTrue(target.is_relative_to(ROOT) and target.exists(), where)
                        if url.fragment and target.suffix == ".md":
                            self.assertIn(unquote(url.fragment), docs[target], where)

    def test_knowledge_mirrors(self):
        """Use the indexed revision and prefer bundled content whenever available."""
        index = json.loads((KNOWLEDGE / "index.json").read_bytes())
        sha = index["sourceSha"]
        source = f"{index['source']}/raw/{sha}/"
        bundled = {
            e["sourceUrl"].removeprefix(source): KNOWLEDGE / e["file"]
            for e in index["entries"]
        }
        mirrors = ("https://github.com/openharmony/docs/blob/",
                   "https://raw.githubusercontent.com/openharmony/docs/")
        for path in bundled.values():
            for number, line in prose(path):
                for link in re.findall(r"\]\((https://[^\s)]+)\)", line):
                    if not link.startswith(mirrors):
                        continue
                    base = mirrors[0] if urlsplit(link).path.endswith(".md") else mirrors[1]
                    prefix = f"{base}{sha}/"
                    with self.subTest(file=path.name, line=number, link=link):
                        self.assertTrue(link.startswith(prefix))
                        url = urlsplit(link.removeprefix(prefix))
                        target = bundled.get(unquote(url.path))
                        if target:
                            self.assertTrue(url.fragment)
                            self.assertNotIn(unquote(url.fragment), anchors(target))

    def test_knowledge_index(self):
        index = json.loads((KNOWLEDGE / "index.json").read_bytes())
        entries = index["entries"]
        self.assertEqual(len(entries), 28)
        for key in ("id", "file", "sourceUrl"):
            self.assertEqual(len({e[key].lower() for e in entries}), len(entries), key)
        self.assertEqual({e["file"] for e in entries}, {p.name for p in KNOWLEDGE.glob("*.md")})
        self.assertEqual(index["totalBytes"], sum(e["bytes"] for e in entries))
        self.assertRegex(index["sourceSha"], r"^[0-9a-f]{40}$")
        prefix = f"{index['source']}/raw/{index['sourceSha']}/"
        for entry in entries:
            with self.subTest(topic=entry["id"]):
                data = (KNOWLEDGE / entry["file"]).read_bytes()
                self.assertEqual(len(data), entry["bytes"])
                self.assertEqual(hashlib.sha256(data).hexdigest(), entry["sha256"])
                self.assertTrue(entry["sourceUrl"].startswith(prefix))
                topic = knowledge("read", entry["id"])
                self.assertEqual(len(topic["headings"]), entry["headingCount"])
                self.assertEqual(topic["sourceUrl"], entry["sourceUrl"])
                if entry.get("excerpted"):
                    # A selected section may include unlisted subheadings (e.g. Navigation overloads).
                    titles = iter(h["title"] for h in topic["headings"])
                    for selected in entry["keptSections"]:
                        self.assertIn(selected, titles)

    def test_official_docs(self):
        subprocess.run(["node", "--test", "official-docs.test.mjs"],
                       cwd=REFS / "official-docs", check=True)

    def test_knowledge_cli(self):
        self.assertEqual(knowledge("catalog")["total"], 28)
        results = knowledge("search", "Navigation", "路由")["results"]
        self.assertIn("Navigation", [item["id"] for item in results])
        section = knowledge("read", "Navigation", "1")
        self.assertTrue(section["content"])
        self.assertEqual(section, knowledge("read", "Navigation", section["section"]["title"]))

    def test_immersive_light_suite(self):
        subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
                       cwd=IMMERSIVE, check=True)

    def test_immersive_light_audit(self):
        script = IMMERSIVE / "scripts/audit_hds_effects.py"
        with tempfile.TemporaryDirectory() as folder:
            project = Path(folder) / "sample app"
            project.mkdir()
            (project / "build-profile.json5").write_text(
                "{ app: { products: [{ compatibleSdkVersion: '6.1.0(23)', "
                "compileSdkVersion: '26.0.1', targetSdkVersion: '26.0.0' }] } }", encoding="utf-8"
            )
            page = project / "Home.ets"
            sample = ("const level = hdsMaterial.MaterialLevel.GENTLE\n"
                      "Row().systemMaterial(material).backgroundBlurStyle(style)\n"
                      "win.on('avoidAreaChange', listener)\n")
            page.write_text(sample, encoding="utf-8")
            command = [sys.executable, "-B", script, "."]
            report = json.loads(subprocess.check_output([*command, "--json"], cwd=project))
            self.assertEqual(report["files_scanned"], 2)
            self.assertEqual(report["signals"]["custom_material"]["locations"], ["Home.ets:1"])
            self.assertEqual({w["code"] for w in report["warnings"]},
                             {"HDS001", "MAT001", "WIN003", "CFG003"})
            self.assertEqual(page.read_text(encoding="utf-8"), sample)
            markdown = subprocess.check_output(command, cwd=project, encoding="utf-8")
            self.assertIn("HDS001", markdown)
            self.assertIn("Home.ets:1", markdown)

            page.write_text("const level = hdsMaterial.MaterialLevel.ADAPTIVE\n"
                            "if (deviceInfo.apiAvailable('26.0.0')) { Row().systemMaterial(material) }\n"
                            "win.on('avoidAreaChange', listener)\n"
                            "win.off('avoidAreaChange', listener)\n", encoding="utf-8")
            fixed = json.loads(subprocess.check_output([*command, "--json"], cwd=project))
            self.assertEqual(fixed["warnings"], [])

    def test_fault_triage(self):
        script = REFS / "fault-log-analysis/scripts/identify_fault_log.py"
        cases = {
            "js_crash": "Reason: TypeError\nError message: undefined\nStacktrace:\n"
                        "    at foo (abc.ets:1:2)\n    at main (index.ets:10:8)",
            "cpp_crash": "Reason: Signal:SIGSEGV\nFault thread info:\n"
                         "#00 pc 00001234 /system/lib64/foo.so\n#01 pc 00005678 /system/lib64/bar.so\nRegisters:",
            "app_freeze": "Reason: THREAD_BLOCK_6S\nMSG: main thread blocked\nTid: 1234\nName: main",
            "unknown": "ordinary log message",
        }
        for kind, sample in cases.items():
            with self.subTest(kind=kind):
                log = "Timestamp: 2026-01-01 12:00:00\nPid: 1234\n" + sample
                result = subprocess.check_output([sys.executable, "-B", script, "--stdin"],
                                                 input=log.encode())
                self.assertEqual(json.loads(result)["type"], kind)

    def test_fault_evidence(self):
        triage = REFS / "fault-log-analysis/scripts/identify_fault_log.py"
        log = "Timestamp: 2026-01-01 12:00:00\nPid: 12\nReason: BusinessError\nError message: failed\nStacktrace:\n"
        verdict = json.loads(subprocess.check_output([sys.executable, triage, "--stdin"], input=log.encode()))
        self.assertEqual(verdict["type"], "js_crash")
        parser = REFS / "arkts-crash-debugging/scripts/parse-jscrash-log.mjs"
        output = subprocess.check_output(
            ["node", parser, "--source", "hilog", "--log-text", "Page created"], encoding="utf-8"
        )
        self.assertIn("status: no_crash_signature", output)
        self.assertIn("white-screen", output)

    def test_fault_reports(self):
        script = REFS / "fault-log-analysis/scripts/export_report.py"
        with tempfile.TemporaryDirectory() as folder:
            body = Path(folder) / "报告正文.md"

            def render(kind, content):
                body.write_text(content, encoding="utf-8")
                output = subprocess.check_output(
                    [sys.executable, script, "--type", kind, "--input", body],
                    cwd=folder, encoding="utf-8",
                )
                return Path(output.strip()).read_text(encoding="utf-8")

            page = render("white_screen", "# 页面空白\n\n## 验证状态\n运行时未验证")
            self.assertIn("非崩溃型白屏", page)
            report = render("js_crash", "# 合并报告\n## JSCrash\n### 日志 1\n#### 证据\n"
                            "| 帧 | 文件 |\n|---|---|\n| entry\\|app | Main.ets |\n")
            self.assertIn('class="table-wrap"', report)
            self.assertIn("<td>entry|app</td><td>Main.ets</td>", report)
            self.assertIn('class="toc-2">日志 1</a>', report)
            self.assertNotIn("证据</a>", report)

    def test_llvm_tool_discovery(self):
        script = REFS / "fault-log-analysis/references/cppcrash/scripts/ohos_llvm_tools.py"
        tools = runpy.run_path(str(script))
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, {"OHOS_SDK": folder}, clear=True):
            root = Path(folder).resolve()
            name = "llvm-addr2line" + tools["_exe_suffix"]()
            for subdir in (".hidden", "node_modules", "x/" * 12, "sdk/custom/llvm/bin"):
                location = root / subdir
                location.mkdir(parents=True)
                (location / name).touch()
            self.assertEqual(tools["_collect_fuzzy_candidates"]("llvm-addr2line"),
                             [root / "sdk/custom/llvm/bin" / name])


if __name__ == "__main__":
    unittest.main(verbosity=2)
