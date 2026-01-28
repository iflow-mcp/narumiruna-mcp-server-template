#!/usr/bin/env python3
"""最简单的测试脚本"""
import sys
sys.path.insert(0, '/app/auto-mcp-upload/data/1827/src')

from mcpservertemplate.server import mcp

# 列出所有工具
tools = mcp._tool_manager._tools

print(f"🛠️  工具总数: {len(tools)}")
print()

for tool_name, tool_info in tools.items():
    print(f"工具名称: {tool_name}")
    print(f"函数: {tool_info.fn}")
    print(f"描述: {tool_info.description if hasattr(tool_info, 'description') else '无描述'}")
    print()