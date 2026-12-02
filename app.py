
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Manufacturing Intelligence",
    page_icon="🏭",
    layout="wide"
)

st.markdown("""
<style>
.main {
    direction: rtl;
    text-align: right;
}
[data-testid="stMetric"] {
    background: #f0f3f7;
    padding: 15px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🏭 Manufacturing Intelligence")
st.subheader("Manufacturing Performance Center")

st.sidebar.title("القائمة الرئيسية")

page = st.sidebar.radio(
    "اختر الصفحة",
    [
        "لوحة المؤشرات الرئيسية",
        "تحليل الإنتاج",
        "تحليل OEE",
        "تحليل الأعطال",
        "تحليل الورديات",
        "خطة العمل"
    ]
)

st.caption("نظام تحليل وإدارة أداء التصنيع")

if page == "لوحة المؤشرات الرئيسية":

    st.header("ملخص الأداء الشهري")

    month = st.selectbox(
        "اختر الشهر",
        ["يناير", "فبراير", "مارس", "أبريل",
         "مايو", "يونيو", "يوليو", "أغسطس",
         "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
    )

    st.divider()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("OEE", "—")
    c2.metric("Availability", "—")
    c3.metric("Performance", "—")
    c4.metric("Quality", "—")

    st.subheader("تحليل الإنتاج")

    p1, p2 = st.columns(2)

    p1.metric("Production Cases", "—")
    p2.metric("Production SU", "—")

    st.info("سيتم ربط المؤشرات بقاعدة البيانات وبيانات الإنتاج الفعلية.")

elif page == "تحليل الإنتاج":
    st.header("تحليل الإنتاج")
    st.info("هنا سنعرض الإنتاج الفعلي والمستهدف بالكرتونة وSU.")

elif page == "تحليل OEE":
    st.header("تحليل OEE")
    st.info("تحليل Availability وPerformance وQuality لكل خط وماكينة ووردية.")

elif page == "تحليل الأعطال":
    st.header("Downtime Analysis")
    st.info("تحليل Machine Breakdown وPerformance Loss وQuality Loss.")

elif page == "تحليل الورديات":
    st.header("Shift Performance")
    st.info("تحليل الأداء حسب رئيس الوردية.")

elif page == "خطة العمل":
    st.header("Action Plan")
    st.info("تسجيل المشكلات والإجراءات والمسؤولين ومتابعة التنفيذ.")

st.divider()
st.caption("Personal Manufacturing Intelligence | Version 1.0")

