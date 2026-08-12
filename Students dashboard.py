import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
    .main {
        background-color: #f5f7fa;
    }

    .title {
        font-size: 40px;
        font-weight: bold;
        color: #1f4e79;
        text-align: center;
    }

    .subtitle {
        text-align: center;
        color: #555;
        font-size: 18px;
        margin-bottom: 25px;
    }

    .card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
        text-align: center;
    }

    .card h2 {
        color: #1f4e79;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- STUDENT DATA ----------------
data = {
    "Student ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": [
        "Aman", "Simran", "Rahul", "Neha",
        "Karan", "Priya", "Arjun", "Anjali"
    ],
    "Age": [20, 21, 19, 20, 22, 21, 20, 19],
    "Course": [
        "BCA", "BCA", "BCA", "BCA",
        "BCA", "BCA", "BCA", "BCA"
    ],
    "Marks": [85, 92, 76, 88, 69, 95, 81, 90],
    "Attendance": [90, 95, 78, 88, 72, 96, 85, 93],
    "Status": [
        "Active", "Active", "Inactive", "Active",
        "Inactive", "Active", "Active", "Active"
    ]
}

df = pd.DataFrame(data)


# ---------------- SIDEBAR ----------------
st.sidebar.title("🎓 Student Dashboard")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Student Data", "Charts"]
)


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    st.markdown(
        '<div class="title">🎓 Student Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Student Management and Data Visualization System</div>',
        unsafe_allow_html=True
    )

    # Metrics
    total_students = len(df)
    active_students = len(df[df["Status"] == "Active"])
    inactive_students = len(df[df["Status"] == "Inactive"])
    average_marks = df["Marks"].mean()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f'<div class="card"><h2>{total_students}</h2>'
            f'<p>Total Students</p></div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f'<div class="card"><h2>{active_students}</h2>'
            f'<p>Active Students</p></div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f'<div class="card"><h2>{inactive_students}</h2>'
            f'<p>Inactive Students</p></div>',
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            f'<div class="card"><h2>{average_marks:.1f}</h2>'
            f'<p>Average Marks</p></div>',
            unsafe_allow_html=True
        )

    st.divider()

    st.subheader("🔍 Active Student Search")

    search = st.text_input(
        "Search student by name",
        placeholder="Enter student name..."
    )

    if search:
        result = df[
            df["Name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

        st.dataframe(
            result,
            use_container_width=True,
            hide_index=True
        )

    else:
        active_df = df[df["Status"] == "Active"]

        st.write("### Active Students")
        st.dataframe(
            active_df,
            use_container_width=True,
            hide_index=True
        )


# ==================================================
# STUDENT DATA
# ==================================================

elif page == "Student Data":

    st.title("📊 Student Data")

    # Search
    search = st.text_input(
        "🔍 Search Student",
        placeholder="Enter name..."
    )

    filtered_df = df.copy()

    if search:
        filtered_df = filtered_df[
            filtered_df["Name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    # Status filter
    status = st.selectbox(
        "Filter by Status",
        ["All", "Active", "Inactive"]
    )

    if status != "All":
        filtered_df = filtered_df[
            filtered_df["Status"] == status
        ]

    # Course filter
    course = st.selectbox(
        "Filter by Course",
        ["All"] + list(df["Course"].unique())
    )

    if course != "All":
        filtered_df = filtered_df[
            filtered_df["Course"] == course
        ]

    # Sorting
    sort_column = st.selectbox(
        "Sort Data By",
        ["Student ID", "Name", "Age", "Marks", "Attendance"]
    )

    sort_order = st.radio(
        "Sort Order",
        ["Ascending", "Descending"],
        horizontal=True
    )

    filtered_df = filtered_df.sort_values(
        by=sort_column,
        ascending=(sort_order == "Ascending")
    )

    st.write("### Filtered Student Data")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# CHARTS
# ==================================================

elif page == "Charts":

    st.title("📈 Student Data Visualization")

    st.write("### Student Marks")

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.bar(
        df["Name"],
        df["Marks"]
    )

    ax.set_xlabel("Students")
    ax.set_ylabel("Marks")
    ax.set_title("Student Marks Comparison")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    st.divider()

    st.write("### Student Attendance")

    fig2, ax2 = plt.subplots(figsize=(10, 5))

    ax2.bar(
        df["Name"],
        df["Attendance"]
    )

    ax2.set_xlabel("Students")
    ax2.set_ylabel("Attendance (%)")
    ax2.set_title("Student Attendance")

    plt.xticks(rotation=45)

    st.pyplot(fig2)
