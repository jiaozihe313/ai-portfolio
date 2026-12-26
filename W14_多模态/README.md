# 华文小助手 v2.0（Capstone）

一个基于 Streamlit 的 AI 中文学习助手，支持「文本问答」和「看图写话出题」两个功能。

## 安装
pip install streamlit openai python-dotenv
# 在 .env 填入密钥（智谱平台 open.bigmodel.cn）：
# DASHSCOPE_API_KEY=你的Key

## 启动
streamlit run app.py
# 浏览器打开 http://localhost:8501

## 已知限制
- 需联网调用云端大模型（glm-4-flash / glm-4v-flash）
- 密钥仅本人使用，绝不提交到仓库
- 图片素材须脱敏或自编，真实学生照片不上传
