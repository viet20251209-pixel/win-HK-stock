import streamlit as st
from hk_stock_analysis_for_claude import analyze_stock_with_claude

st.title("📈 Claude AI 港股实时分析系统")
st.subheader("输入港股代码，一键获取AI分析报告")

symbol = st.text_input("输入港股代码（如 00700.HK）", "00700.HK")

if st.button("开始AI分析"):
    with st.spinner("正在获取数据 + Claude分析中..."):
        try:
            result = analyze_stock_with_claude(symbol)
            st.success("分析完成！")
            st.write(result)
        except Exception as e:
            st.error(f"出错：{e}")