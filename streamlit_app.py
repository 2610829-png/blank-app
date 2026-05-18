import streamlit as st
# 앱 제목 설정
st.title("가장 큰 수 찾기 앱")
st.write("세 개의 정수를 입력하면 가장 큰 수를 찾아줍니다.")

# 1. 입력부: 원본의 input()을 스트림릿 숫 입력창으로 변경
num1 = st.number_input("첫 번째 숫자를 입력하세요 (num1)", value=0, step=1)
num2 = st.number_input("두 번째 숫자를 입력하세요 (num2)", value=0, step=1)
num3 = st.number_input("세 번째 숫자를 입력하세요 (num3)", value=0, step=1)

# 계산하기 버튼 (선택 사항이지만 앱의 직관성을 위해 추가)
if st.button("가장 큰 수 찾기"):
    st.subheader("결과")
    
    # 2. 로직부: 원본의 if-else 구조를 그대로 유지 (오류였던 else: (num3) 부분만 수정)
    if num1 >= num2:
        if num1 >= num3:
            st.write(f"가장 큰 수는 **{num1}**입니다.")
        else:
            st.write(f"가장 큰 수는 **{num3}**입니다.")
    else:
        if num2 >= num3:
            st.write(f"가장 큰 수는 **{num2}**입니다.")
        else:
            st.write(f"가장 큰 수는 **{num3}**입니다.")
