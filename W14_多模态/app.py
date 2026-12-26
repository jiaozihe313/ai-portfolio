import streamlit as st
import os
import base64
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("DASHSCOPE_API_KEY")
client = OpenAI(base_url="https://open.bigmodel.cn/api/paas/v4/", api_key=api_key)

st.title("华文小助手 v2.0")
st.caption("AI 私人中文教练 · Capstone 演示")

st.header("💬 文本问答")
q = st.text_input("输入问题", placeholder="例如：'兔子'和'肚子'的发音有什么不同？")
if q:
    with st.spinner("思考中..."):
        r = client.chat.completions.create(
            model="glm-4-flash",
            messages=[{"role": "user", "content": q}],
        )
    st.write(r.choices[0].message.content)

st.header("🖼️ 看图写话")
img_file = st.file_uploader("上传一张教学图片", type=["jpg", "jpeg", "png"])
if img_file:
    img_b64 = base64.b64encode(img_file.read()).decode()
    with st.spinner("出题中..."):
        r = client.chat.completions.create(
            model="glm-4v-flash",
            messages=[{"role": "user", "content": [
                {"type": "text", "text": "基于这张图出一道国际中文'看图写话'练习题，并附 3 条评分要点。"},
                {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + img_b64}},
            ]}],
        )
    st.write(r.choices[0].message.content)