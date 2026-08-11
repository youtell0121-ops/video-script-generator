import streamlit as st
import os

from utils import generate_script

st.title("视频脚本生成器")

try:
    deepseek_api_key = st.secrets["DEEPSEEK_API_KEY"]
except Exception:
    deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")

subject = st.text_input("请输入视频的主题")
video_length = st.number_input("请输入视频的大致时长（单位：分钟）",min_value=0.1,step=0.1)
creativity = st.slider("请输入视频脚步的创造力（数字小说明更严谨，数字大说明更多样）", min_value=0.0,max_value=1.0,value=0.2,step=0.1)

submit = st.button("生成脚步")

if submit and not deepseek_api_key:
    st.info("没有找到 DeepSeek API 密钥")
    st.stop()
if submit and not subject:
    st.info("请输入视频的主题")
    st.stop()
if submit and not video_length >= 0.1:
    st.info("视频长度需要大于或等于0.1")
    st.stop()
if submit:
    with st.spinner(("AI正在思考中，请稍等...")):
        search_result, title, script = generate_script(subject,video_length,creativity,deepseek_api_key)
    st.success("视频脚步已生成！")
    st.subheader("标题：")
    st.write(title)
    st.subheader("视频脚步：")
    st.write(script)
    with st.expander("维基百科搜索结果"):
        st.info(search_result)
