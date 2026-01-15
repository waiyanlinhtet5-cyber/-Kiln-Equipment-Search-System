import streamlit as st
import pandas as pd

# Website ခေါင်းစဉ်
st.title("🏭 Kiln Equipment Search System")

# Excel ဖိုင်ကို ဖတ်ခြင်း
@st.cache_data # ဒေတာကို ခဏခဏ မဖတ်အောင် သိမ်းထားပေးတာပါ
def load_data():
    return pd.read_excel('equipment_list.xlsx')

try:
    df = load_data()

    # ရှာဖွေရေးအကွက်
    search_query = st.text_input("စက်အမည် ရိုက်ထည့်ပါ (ဥပမာ- FN03):").strip().upper()

    if search_query:
        result = df[df['ID'].astype(str).str.upper() == search_query]

        if not result.empty:
            row = result.iloc[0]
            # ကတ်ပြားပုံစံနဲ့ ပြပေးမယ်
            st.success(f"Found: {search_query}")
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Bearing:** {row['Bearing']}")
                st.write(f"**Oil:** {row['Oil']}")
                st.write(f"**Wrench:** {row['Wrench']}")
            
            with col2:
                st.write(f"**Grease:** {row['Grease']}")
                st.write(f"**Chain Block:** {row['Chain_Block']}")
                st.write(f"**Motor Info:** {row['Motor_Info']}")
        else:
            st.error("ရှာမတွေ့ပါ။ စာလုံးပေါင်း ပြန်စစ်ပေးပါ။")

except Exception as e:
    st.warning("Excel ဖိုင်ကို ရှာမတွေ့သေးပါ။")