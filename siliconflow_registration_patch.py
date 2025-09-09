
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
