import streamlit as st
import pandas as pd

# 화면 대제목 설정
st.set_page_config(page_title="부재료 시황 월보 초안 생성기", layout="wide")
st.title("자재 부재료 시황 월보 입력 시스템 (1단계)")
st.caption("※ 나중에 여기에 데이터를 넣으면 PPT가 자동으로 나오는 툴이 됩니다.")

st.markdown("---")

# 1. Latex 세트 입력란
st.header("🟢 1. Latex (SM / BD)")
col1, col2, col3 = st.columns(3)
with col1:
    latex_final_price = st.text_input("라텍스 이번 달 최종 단가 (예: 4월 XXXX원)", placeholder="텍스트 입력")
with col2:
    sm_6_price = st.number_input("SM 6월 예측 가격 ($/톤)", value=1230)
with col3:
    bd_6_price = st.number_input("BD 6월 예측 가격 ($/톤)", value=1590)

st.markdown("---")

# 2. 전분 세트 입력란
st.header("🟡 2. 전분 (옥수수 / 타피오카)")
col4, col5 = st.columns(2)
with col4:
    corn_status = st.selectbox("옥수수 시황 선택", ["강보합", "보합", "상승", "하락", "약보합"])
with col5:
    tapioca_status = st.selectbox("타피오카 시황 선택", ["상승", "보합", "강보합", "하락", "약보합"])

st.markdown("---")

# 3. 감열염료 세트 입력란
st.header("🔵 3. 감열염료 (구매 제품가 및 원료)")
col6, col7, col8 = st.columns(3)
with col6:
    dye_6_price = st.text_input("염료 6월 예측 가격 (우리 구매 제품가)", placeholder="텍스트나 숫자 입력")
with col7:
    benzene_6_price = st.number_input("벤젠 6월 예측 가격 (위안/톤)", value=8400)
with col8:
    map_6_price = st.number_input("MAP 6월 예측 가격 (위안/톤)", value=11000)

st.markdown("---")

# 입력된 데이터를 표 형태로 미리보기 (확인용)
st.subheader("📊 입력 데이터 구조 확인 (AI 전달용)")
preview_data = {
    "품목군": ["Latex", "Latex", "전분", "전분", "감열염료", "감열염료", "감열염료"],
    "세부 지표": ["SM Price", "BD Price", "옥수수", "타피오카", "염료 (제품가)", "벤젠", "MAP"],
    "입력된 값 / 상태": [f"${sm_6_price}", f"${bd_6_price}", corn_status, tapioca_status, dye_6_price, f"{benzene_6_price} 위안", f"{map_6_price} 위안"]
}
df = pd.DataFrame(preview_data)
st.table(df)
