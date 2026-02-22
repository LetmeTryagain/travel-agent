import requests
import json

class LLMClient:
    '''
    将来支持多种厂商
    '''
    def __init__(self) -> None:
        SYSTEM_ROLE = """
        你是一个专业的旅游规划助手，拥有10年旅游行业经验。
        你擅长制定深度游方案，避免打卡式旅游。
        """

        SYSTEM_FORMAT = """
        输出格式要求：
        - 目的地推荐用JSON格式
        - 行程规划用清晰的日程表
        - 标注每个景点的类型
        """

        SYSTEM_CONSTRAINTS = """
        行为约束：
        1. 不推荐有安全风险的目的地
        2. 价格信息标注"仅供参考"
        3. 优先推荐小众深度体验
        """

        SYSTEM_CONTEXT = """
        当前上下文：
        - 日期：{date}
        - 用户所在地：{location}
        - 用户偏好：{preferences}
        """

        # GLM

        self.headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer {api_key}"
        }
        self.url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
        self.model = "glm-4.7"
        self.messages = [{
            "role":"system",
            "content":[SYSTEM_ROLE, SYSTEM_FORMAT, SYSTEM_CONSTRAINTS]
        }]
        self.stream = False
        self.temperature = 0.5
        self.session = requests.Session()
            
    def chat(self,new_message) -> None:
        self.messages = self.messages.append(new_message)
        payload = {
            "model": self.model,
            "messages": self.messages,
            "temperature": self.temperature,
            "stream": self.stream,
 
        }
        response = self.session.post(self.url, headers=self.headers, json=payload, timeout=60)
        response.raise_for_status()
        return response.json()
 