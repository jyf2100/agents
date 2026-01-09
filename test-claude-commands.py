#!/usr/bin/env python3
"""
测试Claude Code命令系统
验证ai-clone命令是否正确注册
"""

import subprocess
import json
import sys

def test_claude_commands():
    """测试Claude命令列表"""
    print("🔍 检查Claude Code命令系统...")

    try:
        # 获取所有可用命令
        result = subprocess.run(['claude', '--help'], capture_output=True, text=True, timeout=10)

        if result.returncode == 0:
            print("✅ Claude CLI响应正常")

            # 检查输出中是否包含ai-clone相关内容
            help_output = result.stdout
            if 'ai-clone' in help_output.lower():
                print("✅ 找到ai-clone相关命令")
            else:
                print("⚠️ help输出中未找到ai-clone命令")

            # 尝试列出技能
            print("\n📋 检查已加载的技能...")
            try:
                # 尝试使用--list-skills或类似命令
                result = subprocess.run(['claude', '--list'], capture_output=True, text=True, timeout=10)
                if result.returncode == 0:
                    print("✅ 技能列表获取成功")
                    if 'ai-clone' in result.stdout:
                        print("✅ ai-clone技能已加载")
                    else:
                        print("❌ ai-clone技能未在列表中")
                        print("\n输出内容：")
                        print(result.stdout[:500])
                else:
                    print("⚠️ 无法获取技能列表")
            except:
                print("⚠️ 列表命令不可用")

        else:
            print(f"❌ Claude CLI错误: {result.stderr}")

    except subprocess.TimeoutExpired:
        print("❌ 命令超时")
    except FileNotFoundError:
        print("❌ Claude CLI未找到")
    except Exception as e:
        print(f"❌ 错误: {e}")

def check_plugin_config():
    """检查插件配置"""
    print("\n📁 检查插件配置...")

    config_path = "./.claude-plugin/marketplace.json"
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)

        # 查找ai-clone插件
        ai_clone_found = False
        for plugin in config.get('plugins', []):
            if plugin.get('name') == 'ai-clone':
                ai_clone_found = True
                print("✅ ai-clone插件已注册")
                print(f"   - 版本: {plugin.get('version', 'N/A')}")
                print(f"   - 描述: {plugin.get('description', 'N/A')[:50]}...")
                break

        if not ai_clone_found:
            print("❌ ai-clone插件未在marketplace.json中找到")

    except Exception as e:
        print(f"❌ 读取配置文件失败: {e}")

def suggest_solutions():
    """提供解决方案"""
    print("\n💡 解决方案：")
    print("1. 直接使用Skill模式：")
    print("   claude --skill ./skills/ai-clone")
    print()
    print("2. 检查Claude Code版本：")
    print("   claude --version")
    print()
    print("3. 重新加载配置：")
    print("   可能需要重启Claude Code")
    print()
    print("4. 验证Skill路径：")
    print("   ls -la skills/ai-clone/")

if __name__ == "__main__":
    test_claude_commands()
    check_plugin_config()
    suggest_suggestions()