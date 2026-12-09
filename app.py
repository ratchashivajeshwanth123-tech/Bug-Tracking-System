import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Bug Tracking System",
    page_icon="🐞",
    layout="wide"
)

if "bugs" not in st.session_state:
    st.session_state.bugs = []

bugs = st.session_state.bugs

# SIDEBAR
st.sidebar.title("🐞 BUG TRACKER")
st.sidebar.caption("PROJECT MANAGEMENT")

page = st.sidebar.radio(
    "MY SPACE",
    ["Dashboard", "My Bugs", "Add Bug",
     "Search Bug", "Update Bug Status"]
)

st.sidebar.divider()
st.sidebar.write("👤 Team Member")
st.sidebar.write("Divya Goud")

# HEADER
st.title("🐞 BUG TRACKING SYSTEM")
st.caption("Manage and track your project bugs easily.")

# DASHBOARD
if page == "Dashboard":

    st.subheader("My Dashboard")

    total = len(bugs)
    open_bugs = sum(b["status"] == "Open" for b in bugs)
    progress = sum(b["status"] == "In Progress" for b in bugs)
    closed = sum(b["status"] == "Resolved" for b in bugs)

    overdue = sum(
        b["due_date"] < date.today()
        and b["status"] != "Resolved"
        for b in bugs
    )

    due_today = sum(
        b["due_date"] == date.today()
        and b["status"] != "Resolved"
        for b in bugs
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("📋 Total Bugs", total)
    c2.metric("🟢 Open Bugs", open_bugs)
    c3.metric("✅ Closed Bugs", closed)

    c4, c5 = st.columns(2)

    c4.metric("🔴 Overdue", overdue)
    c5.metric("🟡 Due Today", due_today)

    st.divider()

    st.subheader("Bug Statistics")

    if total > 0:
        chart_data = pd.DataFrame({
            "Status": ["Open", "In Progress", "Resolved"],
            "Number of Bugs": [open_bugs, progress, closed]
        })

        st.bar_chart(
            chart_data.set_index("Status")
        )
    else:
        st.info("No bugs reported yet. Submit your first bug!")

    st.divider()

    st.subheader("Recent Bugs")

    if bugs:
        rows = []
        for b in bugs:
            rows.append({
                "Bug ID": b["id"],
                "Bug Title": b["title"],
                "Status": b["status"],
                "Assigned To": b["assigned_to"],
                "Due Date": b["due_date"]
            })

        st.dataframe(
            pd.DataFrame(rows),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No bugs available.")

# MY BUGS
elif page == "My Bugs":

    st.subheader("📋 My Bugs")

    if bugs:
        for b in bugs:
            with st.expander(
                f'{b["id"]} - {b["title"]}'
            ):
                st.write("Description:", b["description"])
                st.write("Assigned To:", b["assigned_to"])
                st.write("Due Date:", b["due_date"])
                st.write("Status:", b["status"])
    else:
        st.info("No bugs available.")

# ADD BUG
elif page == "Add Bug":

    st.subheader("➕ Submit New Bug")

    with st.form("add_bug_form"):

        bug_id = st.text_input("Bug ID")
        title = st.text_input("Bug Title")
        description = st.text_area("Bug Description")
        assigned_to = st.text_input("Assigned Team Member")

        due_date = st.date_input(
            "Due Date",
            value=date.today()
        )

        submit = st.form_submit_button(
            "Submit Bug"
        )

        if submit:
            if not bug_id or not title or not description:
                st.error("Please fill all required fields.")

            elif any(b["id"] == bug_id for b in bugs):
                st.error("Bug ID already exists.")

            else:
                bugs.append({
                    "id": bug_id,
                    "title": title,
                    "description": description,
                    "assigned_to": assigned_to,
                    "status": "Open",
                    "due_date": due_date
                })

                st.success("Bug submitted successfully!")
                st.rerun()

# SEARCH BUG
elif page == "Search Bug":

    st.subheader("🔍 Search Bug")

    search_id = st.text_input("Enter Bug ID")

    if st.button("Search"):
        found = False

        for b in bugs:
            if b["id"].lower() == search_id.lower():
                st.success("Bug Found!")

                st.write("Bug ID:", b["id"])
                st.write("Title:", b["title"])
                st.write("Description:", b["description"])
                st.write("Assigned To:", b["assigned_to"])
                st.write("Status:", b["status"])
                st.write("Due Date:", b["due_date"])

                found = True

        if not found:
            st.error("Bug not found.")

# UPDATE BUG STATUS
elif page == "Update Bug Status":

    st.subheader("🔄 Update Bug Status")

    bug_id = st.text_input("Enter Bug ID")

    status = st.selectbox(
        "Select New Status",
        ["Open", "In Progress", "Resolved"]
    )

    if st.button("Update Status"):

        found = False

        for b in bugs:
            if b["id"] == bug_id:
                b["status"] = status
                found = True
                st.success("Bug status updated successfully!")
                break

        if not found:
            st.error("Bug ID not found.")