import streamlit as st

st.title('Nha hang cao cap')
khai_vi = ['Bánh mì nướng', 'Súp hành Tây', 'Salad', 'Gỏi cuốn', 'Bánh mì bơ']
chinh = ['pizza', 'pad thái', 'steak', 'moussaka', 'paella']
trang_mieng = ['Cheesecake', 'Tiramisu', 'Creme brulee', 'Panna cotta', 'Trifle']
with st.form(key='thuc_don'):
    st.write('Vui long chon thuc don')
    op1 = st.multiselect('Khai vi', khai_vi)
    op2 = st.multiselect('Mon chinh', chinh)
    op3 = st.multiselect('Trang mieng:', trang_mieng)
    sub = st.form_submit_button('Xac nhan!')
if sub:
    if len(op1) == 0 and len(op2) == 0 and len(op3) == 0:
        st.warning('Bạn chua chọn mon nào')
    else:
        st.write('DS mon da chon:')
        st.write('Mon Khai vị')
        if len(op1) == 0: st.write('Khong chon')
        else:
            for x in op1: st.write(x)
        st.write('Mon chính')
        if len(op2) == 0:
            st.write('Khong chon')
        else:
            for x in op2: st.write(x)
        st.write('Mon trang mieng')
        if len(op3) == 0:
            st.write('Khong chon')
        else:
            for x in op3: st.write(x)
