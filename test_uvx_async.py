#!/usr/bin/env python3
"""测试uvx版本的FastMCP服务器"""
import asyncio
import json
import sys
import subprocess

async def test_uvx_server():
    """测试uvx FastMCP服务器"""
    print("🚀 使用uvx启动FastMCP服务器...")

    # 构建uvx命令
    cmd = [
        "/usr/local/bin/uvx",
        "--from",
        "/app/auto-mcp-upload/data/1827/dist/iflow_mcp_narumiruna_mcpservertemplate-0.0.0-py3-none-any.whl",
        "mcpservertemplate"
    ]

    print(f"命令: {' '.join(cmd)}")

    # 启动服务器进程
    proc = await asyncio.create_subprocess_exec(
        *cmd,
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )

    # 等待服务器启动
    await asyncio.sleep(5)

    # 检查进程是否还在运行
    if proc.returncode is not None:
        print(f"❌ 服务器已退出，返回码: {proc.returncode}")
        stdout, stderr = await proc.communicate()
        if stderr:
            print(f"错误输出: {stderr.decode()}")
        if stdout:
            print(f"标准输出: {stdout.decode()}")
        return False

    print("✅ 服务器启动成功")

    # 发送初始化请求
    init_request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "clientInfo": {"name": "test-client", "version": "1.0.0"}
        }
    }

    print("📤 发送初始化请求...")
    proc.stdin.write((json.dumps(init_request) + "\n").encode())
    await proc.stdin.drain()

    # 读取响应
    try:
        response_line = await asyncio.wait_for(proc.stdout.readline(), timeout=15)
        if response_line:
            response = json.loads(response_line.decode())
            print(f"📥 收到响应: {response.get('id', 'unknown')}")

            if "error" in response:
                print(f"❌ 初始化失败: {response['error']}")
                return False
            print("✅ 初始化成功")

            # 发送工具列表请求
            tools_request = {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/list"
            }

            print("📤 发送工具列表请求...")
            proc.stdin.write((json.dumps(tools_request) + "\n").encode())
            await proc.stdin.drain()

            # 读取工具列表响应
            tools_response_line = await asyncio.wait_for(proc.stdout.readline(), timeout=15)
            if tools_response_line:
                tools_response = json.loads(tools_response_line.decode())
                print(f"📥 收到工具列表响应")

                if "result" in tools_response and "tools" in tools_response["result"]:
                    tools = tools_response["result"]["tools"]
                    print(f"✅ 成功获取到 {len(tools)} 个工具:")
                    for tool in tools:
                        print(f"   - {tool.get('name', 'unknown')}: {tool.get('description', 'no description')}")
                    return True
                else:
                    print("⚠️  工具列表格式不符合预期")
                    print(f"响应内容: {tools_response}")
                    return False
        else:
            print("❌ 未收到响应")
            return False

    except asyncio.TimeoutError:
        print("❌ 响应超时")
        return False
    except json.JSONDecodeError as e:
        print(f"❌ JSON解析失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        # 清理进程
        proc.terminate()
        try:
            await asyncio.wait_for(proc.wait(), timeout=5)
        except asyncio.TimeoutError:
            proc.kill()
            await proc.wait()

if __name__ == "__main__":
    success = asyncio.run(test_uvx_server())
    sys.exit(0 if success else 1)