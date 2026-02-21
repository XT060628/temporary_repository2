import streamlit as st
from utils import generate_rednote

st.header("爆款小红书写作助手")

with st.sidebar:
    deepseek_api_key = st.text_input("请输入deepseekAPI密钥：" , type = "password")
    st.markdown("[获取deepseekAPI密钥](https://platform.deepseek.com)")

subject = st.text_input("请输入视频的主题：")

creativity = st.slider("请输入视频脚本的创造性（数字越小生成的内容就越严谨，数字越大生成的内容就越多样）：" ,
                       min_value = 0.1 ,
                       max_value = 2.0 ,
                       value = 0.2 ,
                       step = 0.1)

submit = st.button("开始写作")
if submit and not deepseek_api_key:
    st.info("deepseekAPI密钥不能为空！")
    st.stop()
if submit and not subject:
    st.info("主题不能为空！")
    st.stop()
if submit:
    with st.spinner("AI正在努力创作中，请稍候......"):
        result = generate_rednote(subject , deepseek_api_key , creativity)
        st.divider()
    left_column, right_column = st.columns(2)
    with left_column:
        for i, title in enumerate(result.title, start=1):
            st.markdown(f"##### 小红书标题{i}：")
            st.write(title)
    with right_column:
        st.markdown("##### 小红书正文：")
        st.write(result.content)