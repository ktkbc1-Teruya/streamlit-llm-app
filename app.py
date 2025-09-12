import streamlit as st
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

# .env を読み込む
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# LLMの設定（モデルを gpt-4o に変更）
llm = ChatOpenAI(openai_api_key=api_key, model="gpt-4o")

st.title("💡 LLM 専門家アプリ")
st.write("ラジオボタンで専門家を選び、質問を入力してください。")

# 専門家の選択
role = st.radio("専門家を選択してください：", ["医者", "弁護士"])

# 入力フォーム
user_input = st.text_input("ご質問を入力してください")

def ask_expert(input_text, expert_role):
    """専門家の種類に応じてLLMに質問する関数"""
    if expert_role == "医者":
        system_prompt = "あなたは優秀な医者です。健康や病気について、やさしく答えてください。"
    elif expert_role == "弁護士":
        system_prompt = "あなたは経験豊富な弁護士です。法律の観点からわかりやすく答えてください。"
    else:
        system_prompt = "あなたは親切なアシスタントです。"

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=input_text)
    ]

    # invoke ではなく .invoke を直接呼び出す
    response = llm.invoke(messages)
    return response.content

# ボタンが押されたら処理
if st.button("送信"):
    if user_input.strip():
        try:
            answer = ask_expert(user_input, role)
            st.success("回答:")
            st.write(answer)
        except Exception as e:
            st.error(f"エラーが発生しました: {e}")
    else:
        st.warning("質問を入力してください。")



