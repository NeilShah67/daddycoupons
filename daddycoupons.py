import streamlit as st
new_labels=["100 Kisses(Click me to use)","Free Car Wash(Click me to use)","Cuddling For 1hr(Click me to use)","I Go Play pickleball With You(Click me to use)","Party Night(Click me to use)"]
for i in range(5):
    state=st.session_state.get(f"b{i}", "Reveal")
    label=state if state!="gone"else"Used"
    key=f"b_{i}_{state}"
    if st.button(label,key=key):
        if state=="Reveal":
            st.session_state[f"b{i}"]=new_labels[i]
        else:
            st.session_state[f"b{i}"]="gone"
