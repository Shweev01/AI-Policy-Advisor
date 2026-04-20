# import streamlit as st
# import pandas as pd
# import requests
# import os

# # =========================================
# # CONFIG
# # =========================================
# st.set_page_config(page_title="Gov Scheme Portal", layout="wide")

# # =========================================
# # LOAD DATA (IMPORTANT)
# # =========================================
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# csv_path = os.path.join(BASE_DIR, "data", "central_gov_schemes_india.csv")

# df = pd.read_csv(csv_path)

# # =========================================
# # SESSION STATE
# # =========================================
# if "page" not in st.session_state:
#     st.session_state.page = "Home"

# if "selected_scheme" not in st.session_state:
#     st.session_state.selected_scheme = None

# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # =========================================
# # CSS (GOV STYLE)
# # =========================================
# st.markdown("""
# <style>

# body {
#     background-color: #f5f7fa;
# }

# .header {
#     background: linear-gradient(90deg,#FF9933,white,#138808);
#     padding: 15px;
#     text-align: center;
#     font-size: 28px;
#     font-weight: bold;
# }

# .ministry {
#     background-color: #0b3d91;
#     color: white;
#     padding: 10px;
#     text-align: center;
#     font-size: 18px;
# }

# .card {
#     background: white;
#     padding: 20px;
#     border-radius: 12px;
#     margin-bottom: 15px;
#     box-shadow: 0px 3px 10px rgba(0,0,0,0.08);
# }

# .footer {
#     margin-top: 50px;
#     padding: 20px;
#     background-color: #0b3d91;
#     color: white;
#     text-align: center;
# }

# </style>
# """, unsafe_allow_html=True)

# # =========================================
# # HEADER
# # =========================================
# st.markdown('<div class="header">🇮🇳 Government Scheme Intelligence Portal</div>', unsafe_allow_html=True)
# st.markdown('<div class="ministry">Ministry of Electronics & IT | Government of India</div>', unsafe_allow_html=True)

# # =========================================
# # NAVBAR
# # =========================================
# col1, col2, col3 = st.columns(3)

# with col1:
#     if st.button("🏠 Home"):
#         st.session_state.page = "Home"
#         st.session_state.selected_scheme = None

# with col2:
#     if st.button("📂 Schemes"):
#         st.session_state.page = "Schemes"
#         st.session_state.selected_scheme = None

# with col3:
#     if st.button("🤖 AI Advisor"):
#         st.session_state.page = "AI"

# st.markdown("---")

# # =========================================
# # HOME PAGE
# # =========================================
# if st.session_state.page == "Home":

#     st.title("Welcome")

#     st.subheader("🔥 Popular Schemes")
#     popular = df.sample(3)

#     for _, row in popular.iterrows():
#         st.markdown(f"""
#         <div class="card">
#         <h4>{row['Scheme Name']}</h4>
#         <p>{row['Description'][:100]}...</p>
#         </div>
#         """, unsafe_allow_html=True)

#     st.subheader("📊 Scheme Statistics")

#     col1, col2 = st.columns(2)
#     col1.metric("Total Schemes", len(df))
#     col2.metric("States Covered", df["State"].nunique() if "State" in df.columns else "N/A")

# # =========================================
# # SCHEMES PAGE
# # =========================================
# elif st.session_state.page == "Schemes":

#     # 👉 DETAIL VIEW
#     if st.session_state.selected_scheme:

#         scheme = st.session_state.selected_scheme

#         st.markdown("## 📄 Scheme Details")

#         st.markdown(f"""
#         <div class="card">
#         <h2>{scheme['Scheme Name']}</h2>

#         <p><b>Description:</b> {scheme['Description']}</p>
#         <p><b>Eligibility:</b> {scheme.get('Eligibility', 'Not specified')}</p>
#         <p><b>Benefits:</b> {scheme.get('Benefits', 'Not specified')}</p>

#         <a href="{scheme.get('Official URL', '#')}" target="_blank">
#         🔗 Visit Official Website
#         </a>
#         </div>
#         """, unsafe_allow_html=True)

#         if st.button("⬅ Back"):
#             st.session_state.selected_scheme = None

#     # 👉 LIST VIEW
#     else:

#         st.title("All Government Schemes")

#         search = st.text_input("🔍 Search Scheme")

#         filtered_df = df[
#             df["Scheme Name"].str.contains(search, case=False)
#         ] if search else df

#         for i, row in filtered_df.iterrows():
#             st.markdown(f"""
#             <div class="card">
#             <h4>{row['Scheme Name']}</h4>
#             <p>{row['Description'][:120]}...</p>
#             </div>
#             """, unsafe_allow_html=True)

#             if st.button(f"View Details", key=i):
#                 st.session_state.selected_scheme = row.to_dict()
#                 st.rerun()

# # =========================================
# # AI PAGE
# # =========================================
# elif st.session_state.page == "AI":

#     st.title("AI Scheme Recommendation")

#     for msg in st.session_state.messages:
#         if msg["role"] == "user":
#             st.chat_message("user").write(msg["content"])
#         else:
#             st.chat_message("assistant").write(msg["content"])

#     user_input = st.chat_input("Describe your profile...")

#     if user_input:
#         st.session_state.messages.append({"role": "user", "content": user_input})

#         with st.spinner("Analyzing..."):
#             try:
#                 response = requests.post(
#                     "http://127.0.0.1:8000/ai-recommend",
#                     json={"query": user_input},
#                     timeout=60
#                 )

#                 if response.status_code == 200:
#                     result = response.json().get("response")
#                 else:
#                     result = f"Backend Error {response.status_code}"

#             except Exception as e:
#                 result = str(e)

#         st.session_state.messages.append({"role": "assistant", "content": result})
#         st.rerun()

# # =========================================
# # FOOTER
# # =========================================
# st.markdown("""
# <div class="footer">
# 📞 Contact | 📄 RTI | 🔐 Privacy Policy | ♿ Accessibility <br>
# © Government of India Digital Services
# </div>
# """, unsafe_allow_html=True)

