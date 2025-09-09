#!/usr/bin/env python3
"""
SiliconFlow模型提供者注册修复脚本
解决 'Unknown type value: proxy/siliconflow' 错误
"""

import sys
import os

def fix_siliconflow_registration():
    """手动注册SiliconFlow模型提供者"""
    
    print("=== SiliconFlow模型提供者注册修复脚本 ===")
    print()
    
    try:
        # 导入必要的模块
        from derisk.core.interface.parameter import LLMDeployModelParameters
        from derisk.util.module_utils import ModelScanner
        from derisk.model.proxy.llms.siliconflow import SiliconFlowDeployModelParameters
        
        print("✅ 成功导入必要模块")
        
        # 创建扫描器
        scanner = ModelScanner[LLMDeployModelParameters]()
        
        # 手动注册SiliconFlow提供者
        scanner.register_class(SiliconFlowDeployModelParameters)
        
        print("✅ 成功手动注册SiliconFlowDeployModelParameters")
        
        # 验证注册结果
        registered_items = scanner.get_registered_items()
        
        print(f"📋 当前注册的提供者数量: {len(registered_items)}")
        
        # 检查SiliconFlow是否被注册
        siliconflow_found = False
        for item in registered_items:
            if hasattr(item, 'provider') and item.provider == 'proxy/siliconflow':
                siliconflow_found = True
                print(f"✅ 找到SiliconFlow提供者: {item.__name__}")
                break
        
        if not siliconflow_found:
            print("❌ SiliconFlow提供者仍未正确注册")
            return False
        
        print()
        print("🎉 SiliconFlow模型提供者注册修复完成！")
        print()
        print("📋 现在可以在配置文件中使用:")
        print("provider = \"proxy/siliconflow\"")
        print()
        
        return True
        
    except Exception as e:
        print(f"❌ 修复失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def patch_startup_registration():
    """为启动过程创建补丁"""
    print("=== 创建启动补丁 ===")
    
    patch_content = '''
# SiliconFlow模型提供者注册补丁
def patch_siliconflow_registration():
    """修复SiliconFlow模型提供者注册"""
    try:
        from derisk.core.interface.parameter import LLMDeployModelParameters
        from derisk.util.module_utils import ModelScanner
        from derisk.model.proxy.llms.siliconflow import SiliconFlowDeployModelParameters
        
        scanner = ModelScanner[LLMDeployModelParameters]()
        scanner.register_class(SiliconFlowDeployModelParameters)
        
        print("✅ SiliconFlow模型提供者注册补丁已应用")
        
    except Exception as e:
        print(f"❌ 注册补丁应用失败: {e}")

# 应用补丁
patch_siliconflow_registration()
'''
    
    patch_file = "siliconflow_registration_patch.py"
    with open(patch_file, 'w', encoding='utf-8') as f:
        f.write(patch_content)
    
    print(f"✅ 补丁文件已创建: {patch_file}")
    print()
    print("📋 使用方法:")
    print("在启动服务前运行: uv run python siliconflow_registration_patch.py")
    
    return patch_file

if __name__ == "__main__":
    print("🚀 开始修复SiliconFlow模型提供者注册问题...")
    print()
    
    # 尝试修复注册
    success = fix_siliconflow_registration()
    
    if success:
        print("✅ 修复成功！可以重新启动服务测试")
    else:
        print("❌ 直接修复失败，创建启动补丁...")
        patch_file = patch_startup_registration()
        print(f"📋 请在启动服务前运行补丁: uv run python {patch_file}") 