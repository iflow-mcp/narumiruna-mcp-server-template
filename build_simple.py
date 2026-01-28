#!/usr/bin/env python3
"""简化的构建脚本"""
import os
import sys
import shutil
import json
from pathlib import Path

def create_package():
    """创建Python包"""
    # 创建dist目录
    dist_dir = Path("dist")
    dist_dir.mkdir(exist_ok=True)

    # 创建包结构
    pkg_name = "iflow-mcp_narumiruna_mcpservertemplate"
    pkg_dir = dist_dir / pkg_name

    if pkg_dir.exists():
        shutil.rmtree(pkg_dir)
    pkg_dir.mkdir()

    # 复制源代码
    shutil.copytree("src/mcpservertemplate", pkg_dir / "mcpservertemplate")

    # 创建元数据
    metadata = {
        "name": pkg_name,
        "version": "0.0.0",
        "description": "",
        "author": "narumi",
        "entry_points": {
            "console_scripts": [
                "mcpservertemplate=mcpservertemplate.server:main"
            ]
        }
    }

    # 写入METADATA
    with open(pkg_dir / "METADATA.json", "w") as f:
        json.dump(metadata, f, indent=2)

    # 创建__init__.py
    with open(pkg_dir / "__init__.py", "w") as f:
        f.write(f'"""{pkg_name}"""\n')

    print(f"✅ 包已创建: {pkg_dir}")
    print(f"📦 包名: {pkg_name}")
    print(f"🔧 入口点: mcpservertemplate=mcpservertemplate.server:main")

    return pkg_dir

if __name__ == "__main__":
    try:
        pkg_dir = create_package()
        sys.exit(0)
    except Exception as e:
        print(f"❌ 构建失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)