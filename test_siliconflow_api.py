#!/usr/bin/env python3
"""
硅基流动API连接测试脚本
测试 deepseek-v3.1 模型是否可以正常连接和对话
"""

import os
import sys
import requests
import json
import time
from typing import Dict, Any

def test_siliconflow_api(api_key: str, test_message: str = "你好，请简短回复") -> Dict[str, Any]:
    """
    测试硅基流动API连接
    
    Args:
        api_key: 硅基流动API密钥
        test_message: 测试消息
        
    Returns:
        测试结果字典
    """
    result = {
        "success": False,
        "error": None,
        "response": None,
        "latency": 0,
        "details": {}
    }
    
    # API配置
    api_url = "https://api.siliconflow.cn/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # 请求数据
    data = {
        "model": "deepseek-ai/DeepSeek-V3.1",
        "messages": [
            {
                "role": "user", 
                "content": test_message
            }
        ],
        "max_tokens": 100,
        "temperature": 0.7,
        "stream": False
    }
    
    print("🔍 开始测试硅基流动API连接...")
    print(f"📡 API地址: {api_url}")
    print(f"🤖 模型: deepseek-ai/DeepSeek-V3.1")
    print(f"💬 测试消息: {test_message}")
    print("-" * 50)
    
    try:
        start_time = time.time()
        
        # 发送请求
        response = requests.post(
            api_url,
            headers=headers,
            json=data,
            timeout=30  # 30秒超时
        )
        
        end_time = time.time()
        result["latency"] = round((end_time - start_time) * 1000, 2)  # 毫秒
        
        # 检查响应状态
        result["details"]["status_code"] = response.status_code
        result["details"]["headers"] = dict(response.headers)
        
        if response.status_code == 200:
            response_data = response.json()
            result["success"] = True
            result["response"] = response_data
            
            # 提取回复内容
            if "choices" in response_data and len(response_data["choices"]) > 0:
                reply_content = response_data["choices"][0]["message"]["content"]
                result["details"]["reply"] = reply_content
                result["details"]["usage"] = response_data.get("usage", {})
                
                print("✅ API连接成功！")
                print(f"⏱️  响应时间: {result['latency']}ms")
                print(f"💭 AI回复: {reply_content}")
                print(f"📊 Token使用: {result['details']['usage']}")
                
            else:
                result["error"] = "响应格式异常：缺少choices字段"
                print("❌ 响应格式异常")
                
        else:
            result["error"] = f"HTTP {response.status_code}: {response.text}"
            print(f"❌ API请求失败: {result['error']}")
            
    except requests.exceptions.Timeout:
        result["error"] = "请求超时 (30秒)"
        print("❌ 请求超时")
        
    except requests.exceptions.ConnectionError:
        result["error"] = "网络连接错误"
        print("❌ 网络连接错误")
        
    except json.JSONDecodeError:
        result["error"] = "响应JSON解析失败"
        print("❌ 响应格式错误")
        
    except Exception as e:
        result["error"] = f"未知错误: {str(e)}"
        print(f"❌ 未知错误: {str(e)}")
    
    return result

def test_api_key_validation(api_key: str) -> Dict[str, Any]:
    """
    测试API密钥有效性
    """
    print("\n🔐 测试API密钥有效性...")
    
    # 简单的模型列表请求来验证密钥
    api_url = "https://api.siliconflow.cn/v1/models"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(api_url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            models_data = response.json()
            available_models = [model.get("id", "Unknown") for model in models_data.get("data", [])]
            
            print("✅ API密钥有效")
            print(f"📋 可用模型数量: {len(available_models)}")
            
            # 检查deepseek-v3.1是否可用
            deepseek_available = any("deepseek" in model.lower() for model in available_models)
            if deepseek_available:
                print("✅ DeepSeek模型可用")
            else:
                print("⚠️  未找到DeepSeek模型")
            
            return {"success": True, "models": available_models}
            
        else:
            print(f"❌ API密钥验证失败: HTTP {response.status_code}")
            return {"success": False, "error": response.text}
            
    except Exception as e:
        print(f"❌ 密钥验证异常: {str(e)}")
        return {"success": False, "error": str(e)}

def main():
    """主函数"""
    print("=" * 60)
    print("🚀 硅基流动 API 连接测试工具")
    print("=" * 60)
    
    # 获取API密钥
    api_key = os.getenv("SILICONFLOW_API_KEY")
    
    if not api_key:
        print("❌ 错误: 未找到环境变量 SILICONFLOW_API_KEY")
        print("请设置API密钥:")
        print("export SILICONFLOW_API_KEY=your_api_key")
        sys.exit(1)
    
    print(f"🔑 API密钥: {api_key[:8]}...{api_key[-4:]}")
    
    # 1. 验证API密钥
    key_result = test_api_key_validation(api_key)
    
    if not key_result["success"]:
        print("\n❌ API密钥验证失败，无法继续测试")
        sys.exit(1)
    
    # 2. 测试对话功能
    print("\n" + "=" * 60)
    print("🤖 测试 DeepSeek-V3.1 对话功能")
    print("=" * 60)
    
    test_result = test_siliconflow_api(api_key)
    
    # 输出详细结果
    print("\n" + "=" * 60)
    print("📊 测试结果总结")
    print("=" * 60)
    
    if test_result["success"]:
        print("🎉 所有测试通过！硅基流动API工作正常")
        print(f"⚡ 平均响应时间: {test_result['latency']}ms")
        
        if test_result['latency'] < 3000:
            print("✅ 响应速度良好")
        elif test_result['latency'] < 8000:
            print("⚠️  响应速度一般")
        else:
            print("⚠️  响应速度较慢")
            
    else:
        print("❌ 测试失败！")
        print(f"错误信息: {test_result['error']}")
        
        # 给出建议
        if "timeout" in str(test_result['error']).lower():
            print("\n💡 建议:")
            print("- 检查网络连接")
            print("- 增加超时时间")
            print("- 尝试重新运行测试")
        elif "401" in str(test_result['error']):
            print("\n💡 建议:")
            print("- 检查API密钥是否正确")
            print("- 确认API密钥是否有效")
        elif "429" in str(test_result['error']):
            print("\n💡 建议:")
            print("- 请求频率过高，请稍后重试")
        
    # 配置建议
    print("\n" + "=" * 60)
    print("🔧 OpenDeRisk配置建议")
    print("=" * 60)
    
    if test_result["success"]:
        print("✅ 推荐配置:")
        print("provider = \"proxy/openai\"")
        print("api_url = \"https://api.siliconflow.cn/v1/chat/completions\"")
        print("model = \"deepseek-ai/DeepSeek-V3.1\"")
        
        if test_result['latency'] > 5000:
            print("timeout = 90  # 响应较慢，建议增加超时时间")
        else:
            print("timeout = 60  # 响应正常")
    else:
        print("❌ 请先解决API连接问题再配置OpenDeRisk")

if __name__ == "__main__":
    main() 