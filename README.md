# 华文小助手 Capstone v2.0

面向国际中文教学的 AI 智能助手，整合文本问答、看图写话（多模态）等能力。

## 安装
1. 安装 Python 3.10+ 后，安装依赖：
   pip install streamlit openai python-dotenv
2. 在本地配置 .env（注意：不提交到仓库）：
   DASHSCOPE_API_KEY=你的密钥

## 启动
streamlit run app.py
浏览器打开 http://localhost:8501

## 已知限制
1. 语音转写功能暂未接入，需额外密钥与网络环境；
2. 文本与图像能力依赖云端大模型（glm-4-flash / glm-4v-flash），需联网并配置密钥；
3. 当前聚焦备课与出题场景，批量备课、学情追踪尚未实现；
4. AI 生成内容为辅助建议，使用前需教师人工审核。
