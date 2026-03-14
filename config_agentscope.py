"""
AgentScope 框架配置文件
========================

【文件功能说明】
这个文件负责初始化 AgentScope 框架，这是本系统使用的多智能体开发框架。
AgentScope 是阿里巴巴开源的多智能体框架，提供了智能体开发的基础设施。

【AgentScope 是什么？】
- 一个用于构建多智能体系统的Python框架
- 提供了智能体(Agent)、消息(Message)等核心概念
- 支持多种大语言模型后端
- 简化了智能体之间的通信和协作

【版本兼容性说明】
本文件适配 AgentScope 1.0.16+ 版本。
不同版本的API可能有差异，使用时请注意版本号。
"""

# 导入 agentscope 框架
# 这是框架的主模块，提供了初始化函数和核心功能
import agentscope

# 导入LLM配置
# 从 config.py 文件中获取大语言模型的配置参数
from config import LLM_CONFIG


def init_agentscope():
    """
    初始化 AgentScope 框架
    
    【功能说明】
    这个函数在程序启动时调用，完成框架的基础初始化工作。
    初始化后，系统才能创建和使用智能体。
    
    【重要变化 - AgentScope 1.0.16+ 版本】
    新版本的API有所改变：
    - init()函数不再接受model_configs参数
    - 模型配置改为直接在Agent初始化时指定
    - 这样更加灵活，不同智能体可以使用不同的模型
    
    【参数说明】
    - project: 项目名称，用于标识这个多智能体系统
    - name: 系统实例名称，用于区分不同的运行实例
    - logging_level: 日志级别，控制框架内部的日志输出
    
    【执行流程】
    1. 调用 agentscope.init() 进行框架初始化
    2. 设置项目名称和实例名称
    3. 配置日志级别
    4. 打印初始化成功信息
    """
    # 调用框架的初始化函数
    agentscope.init(
        # 项目名称：用于标识这个差旅规划系统
        project="Aligo-Travel-Planning",
        
        # 实例名称：用于区分不同的运行实例
        name="multi_agent_system",
        
        # 日志级别：INFO级别，记录重要操作信息
        logging_level="INFO"
    )

    # 打印初始化成功信息，显示当前使用的框架版本
    # agentscope.__version__ 获取框架的版本号
    print(f"✓ AgentScope initialized (version: {agentscope.__version__})")


def get_model_config():
    """
    获取模型配置字典
    
    【功能说明】
    这个函数返回一个完整的模型配置字典，
    用于在创建智能体时指定所使用的语言模型。
    
    【返回值】
    返回一个字典，包含以下配置项：
    - model_type: 模型类型标识
    - config_name: 配置名称
    - model_name: 具体的模型名称
    - api_key: API密钥
    - base_url: API服务地址
    - temperature: 温度参数
    - max_tokens: 最大输出长度
    
    【使用场景】
    当创建新的智能体实例时，可以调用此函数获取模型配置：
    ```python
    config = get_model_config()
    agent = SomeAgent(model_config=config)
    ```
    
    【注意事项】
    - 返回的配置与 config.py 中的 LLM_CONFIG 保持一致
    - 如需使用不同的模型，可以修改此函数或直接传入自定义配置
    """
    return {
        # 模型类型：指定使用OpenAI兼容的接口
        # "openai_chat" 表示使用OpenAI格式的聊天模型接口
        # 这是最通用的格式，大多数模型服务都支持
        "model_type": "openai_chat",
        
        # 配置名称：给这个配置起一个名字，方便引用
        # 可以理解为这个配置的"别名"
        "config_name": "doubao_api",
        
        # 模型名称：从 LLM_CONFIG 中获取
        # 指定具体要使用的模型，如 gpt-4, doubao-pro 等
        "model_name": LLM_CONFIG["model_name"],
        
        # API密钥：从 LLM_CONFIG 中获取
        # 用于身份验证，证明你有权访问该服务
        "api_key": LLM_CONFIG["api_key"],
        
        # API基础URL：从 LLM_CONFIG 中获取
        # 模型服务的访问地址
        "base_url": LLM_CONFIG["base_url"],
        
        # 温度参数：从 LLM_CONFIG 中获取，如果没有则使用默认值0.7
        # 控制模型输出的随机性
        "temperature": LLM_CONFIG.get("temperature", 0.7),
        
        # 最大令牌数：从 LLM_CONFIG 中获取，如果没有则使用默认值2000
        # 限制模型单次输出的最大长度
        "max_tokens": LLM_CONFIG.get("max_tokens", 2000),
    }
