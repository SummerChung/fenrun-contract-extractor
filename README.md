# 分潤增補協議書自動辨識工具

這是一個使用 Streamlit 打造的工具，幫助你自動從分潤增補協議書 PDF 中擷取欄位資料並產出 Excel 檔案。

## 使用方式

### 本地端執行

1. 安裝 Python 3.9+
2. 安裝需求套件：

```
pip install -r requirements.txt
```

3. 執行程式：

```
streamlit run app.py
```

4. 開啟網址： http://localhost:8501

### 雲端部署（推薦）

1. 建立 GitHub Repo，將本專案上傳
2. 登入 https://streamlit.io → 選擇「Deploy an app」
3. 連結到你的 GitHub Repo，選擇 `app.py` 即可一鍵部署

系統會產生一個公開網址，可供多人上傳 PDF、自動辨識與下載 Excel。
