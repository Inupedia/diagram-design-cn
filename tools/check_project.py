"""公开 checkout 可复现的结构、资源、样式、家族与工具回归检查入口。"""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

PUBLIC = Path(__file__).resolve().parent.parent
ROOT = PUBLIC / "skills/diagram-design-cn"
sys.path.insert(0, str(ROOT / "scripts"))
from check import verify  # noqa: E402
from style_config import load_config  # noqa: E402
from embed_fonts import EMBED_RE  # noqa: E402
import importlib.util

spec = importlib.util.spec_from_file_location("build_gallery", PUBLIC / "tools/build_gallery.py")
build_gallery = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_gallery)


def check_document_links(public):
    listing = subprocess.run(
        [
            "git", "-C", str(public), "ls-files", "--cached", "--others",
            "--exclude-standard", "-z", "--", "*.md",
        ],
        check=True, capture_output=True, text=True,
    )
    errors = []
    for name in sorted(set(listing.stdout.split("\0")) - {""}):
        path = public / name
        if not path.is_file() or name.startswith(("upstream/", "skills/diagram-design-cn/")):
            # 产物与上游镜像由构建保证；不把其内部英文链接计入仓库文档检查
            if name.startswith(("upstream/",)):
                continue
        if not path.is_file():
            continue
        if name.startswith("upstream/"):
            continue
        if name.startswith("skills/diagram-design-cn/") and "/references/" not in name and not name.endswith("SKILL.md"):
            # 技能产物里的参考文档链接由构建覆盖层保证；只查仓库维护文档与 overlay 源
            pass
        for target in re.findall(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8", errors="ignore")):
            local = target.split("#")[0]
            if not local or re.match(r"[a-z][a-z0-9+.-]*:", local):
                continue
            if not (path.parent / local).exists():
                # 技能产物中指向尚未 relock 的英文透传文件时，允许 overlay 源也算
                if name.startswith("skills/diagram-design-cn/"):
                    overlay = PUBLIC / "overlay/replace" / Path(name).relative_to(ROOT)
                    if overlay.exists() or (PUBLIC / "overlay/add" / Path(name).relative_to(ROOT)).exists():
                        continue
                errors.append(f"{name} 链接失效：{target}")
    return errors


def structural_checks():
    errors = []
    warnings = []
    for path in sorted((ROOT / "assets").glob("*.html")):
        mode = (
            "gallery" if path.name == "index.html"
            else "decorative" if path.name == "icons.html" else "diagram"
        )
        e, w = verify(
            path, mode=mode, gallery_template=PUBLIC / "tools/gallery_template.html"
        )
        errors.extend(f"{path.name}：{x}" for x in e)
        warnings.extend(f"{path.name}：{x}" for x in w)
    catalog = json.loads((ROOT / "references/catalog.json").read_text())
    ids = [x["id"] for x in catalog["types"]]
    if len(ids) != len(set(ids)):
        errors.append("类型清单 ID 重复")
    entry = (ROOT / "SKILL.md").read_text()
    routed = set(re.findall(r"references/type-([\w-]+)\.md", entry))
    if routed != set(ids):
        errors.append(f"入口与资源清单类型不符：{sorted(routed ^ set(ids))}")
    readme = PUBLIC / "README.md"
    if readme.exists():
        declared = re.findall(r"badge/types-(\d+)-|(?<!\d)(\d+)\s*种(?:图表)?类型", readme.read_text())
        if any(int(a or b) != len(ids) for a, b in declared):
            errors.append("README 类型计数与资源清单不同步")
    heading = re.search(r"类型路由（(\d+)）", entry)
    if not heading or int(heading[1]) != len(ids):
        errors.append("入口类型计数与资源清单不同步")
    for item in catalog["types"]:
        for key in ("reference", "example"):
            if not (ROOT / item[key]).is_file():
                errors.append("资源缺失：" + item[key])
        for name in item["variants"]:
            if not (ROOT / "assets" / ("example-" + name + ".html")).is_file():
                errors.append("变体缺失：" + name)
    errors.extend(check_document_links(PUBLIC))
    data = load_config(ROOT / "styles/default.json")
    guide = load_config(ROOT / "references/style-guide.md")
    for key in ("colors", "fonts", "typography"):
        if key in data and key in guide and data[key] != guide[key]:
            errors.append("指南与默认配置不同步：" + key)
    gallery = ROOT / "assets/index.html"
    if gallery.exists():
        def normalize(s):
            return EMBED_RE.sub("", s).strip()
        if normalize(gallery.read_text()) != normalize(build_gallery.build()):
            errors.append("画廊与生成源不同步，请运行 python3 tools/build_gallery.py 后重新构建")
    else:
        errors.append("缺少 assets/index.html，请运行 python3 tools/build_gallery.py")
    return errors, warnings


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tests", action="store_true")
    p.add_argument("--skip-family", action="store_true")
    a = p.parse_args()
    try:
        errors, warnings = structural_checks()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        errors = [str(exc)]
        warnings = []
    for message in errors:
        print("FAIL " + message)
    for message in warnings:
        print("WARN " + message)
    if errors:
        return 1
    if not a.skip_family:
        for script in ("family_check.py", "contrast_check.py"):
            path = PUBLIC / "tools" / script
            if not path.exists():
                continue
            run = subprocess.run([sys.executable, str(path)], cwd=PUBLIC, capture_output=True, text=True)
            if run.returncode:
                print(run.stdout + run.stderr)
                return 1
            if run.stdout.strip():
                print(run.stdout.strip())
    if a.tests:
        run = subprocess.run([sys.executable, "-m", "pytest", "tests", "-q"], cwd=PUBLIC)
        if run.returncode:
            return run.returncode
    print(f'OK 项目检查：{len(list((ROOT/"assets").glob("*.html")))} HTML，{len(warnings)} 警告')
    return 0


if __name__ == "__main__":
    sys.exit(main())
