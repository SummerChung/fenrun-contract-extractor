import streamlit as st
import pandas as pd
import datetime
import fitz  # PyMuPDF
import re

st.title("分潤增補協議書自動辨識工具")
st.markdown("請上傳 PDF 檔案（最多 10 份），系統將自動辨識欄位並產出 Excel。")

uploaded_files = st.file_uploader("上傳 PDF", type="pdf", accept_multiple_files=True)
if uploaded_files:
    if len(uploaded_files) > 10:
        st.error("最多僅能上傳 10 份 PDF。")
    else:
        results = []
        progress = st.progress(0)
        for i, file in enumerate(uploaded_files):
            doc = fitz.open(stream=file.read(), filetype="pdf")
            text = ""
            for page in doc:
                text += page.get_text()

            # 資料擷取邏輯（簡化版本）
            match_email = re.search(r'[\w\.-]+@[\w\.-]+', text)
            match_price = re.search(r"單價[：:]?[\s]*NT\$?([0-9,]+)", text)
            match_total = re.search(r"合計[：:]?[\s]*NT\$?([0-9,]+)", text)
            match_count = re.search(r"EIP聯網機.*?數量.*?[：:]?[\s]*[一二三四五六七八九十百千零]+", text)
            match_commission = re.search(r"分潤乙方新台幣.*?[：:]?[\s]*([一二三四五六七八九十百千零]+)元", text)

            def chinese_to_arabic(chinese_num):
                map = {'零':0,'一':1,'二':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9,'十':10,'百':100,'千':1000,'萬':10000,'壹':1,'貳':2,'參':3,'肆':4,'伍':5,'陸':6,'柒':7,'捌':8,'玖':9,'拾':10,'佰':100,'仟':1000}
                unit = 0
                ldig = []
                for c in reversed(chinese_num):
                    val = map.get(c, None)
                    if val is None:
                        continue
                    if val >= 10:
                        if val > unit:
                            unit = val
                            ldig.append(unit)
                        else:
                            ldig[-1] += val
                    else:
                        if unit:
                            ldig.append(val * unit)
                        else:
                            ldig.append(val)
                if not ldig:
                    return 0
                return sum(ldig)

            results.append({
                "檔名": file.name,
                "Email": match_email.group(0) if match_email else "",
                "單價": match_price.group(1).replace(",", "") if match_price else "",
                "合計": match_total.group(1).replace(",", "") if match_total else "",
                "台數": chinese_to_arabic(match_count.group(0)) if match_count else "",
                "分潤金額": chinese_to_arabic(match_commission.group(1)) if match_commission else ""
            })
            progress.progress((i + 1) / len(uploaded_files))

        df = pd.DataFrame(results)
        today = datetime.datetime.today().strftime("%Y%m%d")
        filename = f"分潤增補匯總_{today}.xlsx"
        df.to_excel(filename, index=False)
        st.success("辨識完成！請下載 Excel：")
        with open(filename, "rb") as f:
            st.download_button("下載 Excel", f, file_name=filename)
