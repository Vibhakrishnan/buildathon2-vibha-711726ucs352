"""
Study & Task Planner (Streamlit)

Run (terminal inside the project-streamlit folder):
    streamlit run app.py
"""

import streamlit as st

# ---------- 1. Page setup ----------
st.set_page_config(page_title="Study & Task Planner", page_icon="📚")

# ---------- 2. Memory (session state) ----------
if "entries" not in st.session_state:
    st.session_state.entries = []

# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("About")
    st.write("A simple study and daily task planner built with Streamlit.")

# ---------- 4. Title ----------
st.title("📚 Study & Task Planner")
st.caption("Organize your study goals and track daily tasks by priority.")

# ---------- 5. Inputs ----------
task = st.text_input("Enter a study topic or task:")
priority = st.selectbox("Select Priority:", ["High 🔴", "Medium 🟡", "Low 🟢"])

# ---------- 6. Action + Logic ----------
if st.button("Add Task"):
    if task.strip():
        st.session_state.entries.append({"task": task, "priority": priority})
        st.success(f"Added: {task}")
    else:
        st.warning("Please enter a task first.")

# ---------- 7. Output ----------
st.subheader("Your Tasks")
st.metric("Total Tasks", len(st.session_state.entries))

if st.session_state.entries:
    for number, item in enumerate(st.session_state.entries, start=1):
        st.write(f"**{number}.** {item['task']} — *{item['priority']}*")
    
    if st.button("Clear All Tasks"):
        st.session_state.entries = []
        st.rerun()
else:
    st.info("No tasks yet. Add one above!")