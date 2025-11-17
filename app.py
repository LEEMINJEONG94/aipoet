from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
import os

st.title("인공지능 시인 :sunglasses:")

# 사이드바에 API 키 입력란 추가
with st.sidebar:
    st.header("설정")
    openai_api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        placeholder="sk-...",
        help="OpenAI API 키를 입력하세요"
    )
    
    if openai_api_key:
        st.success("API 키가 입력되었습니다! ✅")
    else:
        st.warning("API 키를 입력해주세요")

# 메인 화면
content = st.text_input("시의 주제를 제시해주세요")

if content:
    st.write("시의 주제는", content)

# 시 작성 요청하기
if st.button("시 작성 요청하기"):
    if not openai_api_key:
        st.error("⚠️ OpenAI API 키를 먼저 입력해주세요!")
    elif not content:
        st.warning("⚠️ 시의 주제를 입력해주세요!")
    else:
        with st.spinner("시를 작성하는 중입니다...."):
            try:
                # 환경 변수에 API 키 설정
                os.environ["OPENAI_API_KEY"] = openai_api_key
                
                # LLM 초기화
                llm = init_chat_model(
                    "gpt-4o-mini",
                    model_provider="openai",
                    temperature=0.1
                )
                
                # 프롬프트 템플릿 생성
                prompt = ChatPromptTemplate.from_messages([
                    ("system", "You are a helpful assistant."),
                    ("user", "{input}")
                ])
                
                output_parser = StrOutputParser()
                chain = prompt | llm | output_parser
                
                # 시 생성
                result = chain.invoke({"input": content + "에 대한 시를 써줘"})
                
                # 결과 표시
                st.markdown("### 생성된 시")
                st.write(result)
                
            except Exception as e:
                st.error(f"오류가 발생했습니다: {str(e)}")
                st.info("API 키가 올바른지 확인해주세요.")