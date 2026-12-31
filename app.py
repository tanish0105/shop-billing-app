import streamlit as st

st.set_page_config(page_title="Mataji Ele", page_icon="💡", layout="wide")

# ---------- YOUR DATA ----------
price={"switch":15,"light":200,"6amp socket":40,"16amp top":95,"6amp top":50,"wire":1000}
icon={"switch":"🔘","light":"💡","6amp socket":"🔌","16amp top":"⚡","6amp top":"🔋","wire":"🧵"}

# ---------- COLOURS ----------
st.markdown("""
<style>
.banner {background:linear-gradient(90deg,#0b3d91,#1f7ae0); padding:24px; border-radius:14px; margin-bottom:18px;}
.banner h1 {color:white; margin:0; padding:0;}
.banner p {color:#ffe08a; margin:4px 0 0 0; font-size:18px;}
.pic {font-size:60px; text-align:center;}
.name {font-size:20px; font-weight:600; text-align:center;}
.cost {font-size:26px; font-weight:700; text-align:center; color:#1a9c4b;}
.stButton button {background:#ff9f00; color:black; font-weight:700; border:none; width:100%;}
</style>
<div class="banner"><h1>💡 Mataji Electricals</h1><p>Switches, lights, wires and more</p></div>
""", unsafe_allow_html=True)

# ---------- PRODUCT CARDS ----------
columns=st.columns(3)
number=0
for item in price:
    with columns[number%3]:
        with st.container(border=True):
            st.markdown('<div class="pic">'+icon[item]+'</div>', unsafe_allow_html=True)
            st.markdown('<div class="name">'+item+'</div>', unsafe_allow_html=True)
            st.markdown('<div class="cost">₹'+str(price[item])+'</div>', unsafe_allow_html=True)
            quantity=st.number_input("Quantity", min_value=1, step=1, key="q_"+item)
            if st.button("Add sale", key="b_"+item):
                total=price[item]*quantity
                f=open("sales.txt","a")
                f.write(item+","+str(quantity)+","+str(total)+"\n")
                f.close()
                st.success("Added! Bill: ₹"+str(total))
    number=number+1

# ---------- TOTALS ----------
total_billing=0
total_bill=0
big_bill=0
f=open("sales.txt","a")
f.close()
f=open("sales.txt","r")
for line in f:
    parts=line.strip().split(",")
    if len(parts)>=3:
        amount=int(parts[2])
        total_billing=total_billing+amount
        total_bill=total_bill+1
        if amount>big_bill:
            big_bill=amount
f.close()

st.header("📊 All sales so far")
a,b,c=st.columns(3)
a.metric("Total sales", "₹"+str(total_billing))
b.metric("Number of sales", total_bill)
c.metric("Biggest sale", "₹"+str(big_bill))