
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import random
import json
import urllib.request


st.set_page_config(
    page_title="CampusTwin AI",
    page_icon="🏫",
    layout="wide"
)

# ---------- DESIGN ----------

st.markdown("""
<style>
.stApp {
    background-color: #F5F8FC;
    color: #1E293B;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E2E8F0;
}

h1, h2, h3 {
    color: #173B67 !important;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 3px 12px rgba(30, 64, 120, 0.06);
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #174A82 !important;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.title("🏫 CampusTwin AI")
st.caption("SMART CAMPUS • DIGITAL TWIN • RESOURCE INTELLIGENCE")

st.sidebar.title("CAMPUSTWIN")
page = st.sidebar.radio(
    "Navigation",
   [
    "Overview",
    "Campus View",
    "Resource Monitoring",
    "AI Assistant",
    "AI Smart Alerts",
    "Energy Score",
    "Live Simulation"
]
)

# ---------- CAMPUS DATA ----------
buildings = {
    "Main Block": {"students": 320, "electricity": 450, "water": 320},
    "Library": {"students": 85, "electricity": 180, "water": 120},
    "Canteen": {"students": 65, "electricity": 250, "water": 400},
    "Lab Block": {"students": 140, "electricity": 380, "water": 200},
    "Auditorium": {"students": 110, "electricity": 300, "water": 150}
}

total_students = sum(b["students"] for b in buildings.values())
total_electricity = sum(b["electricity"] for b in buildings.values())
total_water = sum(b["water"] for b in buildings.values())

# ---------- OVERVIEW ----------
if page == "Overview":
    st.subheader("📊 Campus Overview")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🏢 Buildings", len(buildings))
    c2.metric("👨‍🎓 Students", total_students)
    c3.metric("⚡ Electricity", f"{total_electricity} kWh")
    c4.metric("💧 Water", f"{total_water} L")

    st.divider()

    st.subheader("📍 Building Status")

    for name, data in buildings.items():
        with st.container(border=True):
            col1, col2, col3 = st.columns(3)
            col1.markdown(f"**🏢 {name}**")
            col2.metric("Students", data["students"])
            col3.metric("Electricity", f'{data["electricity"]} kWh')

    st.divider()
    st.subheader("⚡ Campus Electricity Distribution")

    df = pd.DataFrame({
        "Building": list(buildings.keys()),
        "Electricity": [
            b["electricity"] for b in buildings.values()
        ]
    })

    fig = go.Figure(go.Bar(
        x=df["Building"],
        y=df["Electricity"],
        marker_color="#38bdf8"
    ))

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1120",
        plot_bgcolor="#111c30",
        height=350,
        margin=dict(l=10, r=10, t=20, b=10)
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------- CAMPUS VIEW ----------


# ---------- CAMPUS VIEW: 3D DIGITAL TWIN ----------

elif page == "Campus View":

    st.subheader("🏫 Cambridge Institute of Technology")
    st.caption(
        "KR Puram, Bengaluru | Interactive 3D Digital Campus"
    )

    # Approximate campus layout.
    # Coordinates are illustrative, not surveyed measurements.

    campus_buildings = [
        {
            "name": "PU COLLEGE",
            "x": 55, "y": 48, "w": 18, "d": 12, "h": 13,
            "color": "#E8E4D8"
        },
        {
            "name": "HOSTEL",
            "x": 78, "y": 48, "w": 17, "d": 12, "h": 16,
            "color": "#E5D5C5"
        },
        {
            "name": "ENGINEERING BLOCK 1",
            "x": 77, "y": 27, "w": 18, "d": 15, "h": 19,
            "color": "#DCE6EA"
        },
        {
            "name": "ENGINEERING BLOCK 2",
            "x": 55, "y": 16, "w": 20, "d": 14, "h": 17,
            "color": "#E5E5E5"
        },
        {
            "name": "MAIN BLOCK",
            "x": 25, "y": 10, "w": 20, "d": 15, "h": 20,
            "color": "#DDE7EB"
        },
        {
            "name": "DEGREE COLLEGE",
            "x": 5, "y": 10, "w": 16, "d": 13, "h": 14,
            "color": "#E8DFD0"
        },
        {
            "name": "ONLINE EXAM CENTRE",
            "x": 28, "y": 31, "w": 12, "d": 9, "h": 10,
            "color": "#D8E4D5"
        },
        {
            "name": "CANTEEN",
            "x": 48, "y": 3, "w": 11, "d": 8, "h": 7,
            "color": "#E8D8B8"
        }
    ]

    fig3d = go.Figure()

    # ---------- HELPER: CREATE 3D BUILDING ----------

    def add_building(fig, b):

        x, y = b["x"], b["y"]
        w, d, h = b["w"], b["d"], b["h"]

        vertices = [
            (x, y, 0),
            (x+w, y, 0),
            (x+w, y+d, 0),
            (x, y+d, 0),
            (x, y, h),
            (x+w, y, h),
            (x+w, y+d, h),
            (x, y+d, h)
        ]

        faces = [
            (0, 1, 5), (0, 5, 4),
            (1, 2, 6), (1, 6, 5),
            (2, 3, 7), (2, 7, 6),
            (3, 0, 4), (3, 4, 7),
            (4, 5, 6), (4, 6, 7),
            (0, 3, 2), (0, 2, 1)
        ]

        fig.add_trace(go.Mesh3d(
            x=[v[0] for v in vertices],
            y=[v[1] for v in vertices],
            z=[v[2] for v in vertices],
            i=[f[0] for f in faces],
            j=[f[1] for f in faces],
            k=[f[2] for f in faces],
            color=b["color"],
            flatshading=True,
            name=b["name"],
            hovertext=b["name"],
            hoverinfo="text",
            showscale=False
        ))

        # Windows on the front-facing side

        for floor in range(1, int(h / 3) + 1):

            for window in range(1, int(w / 2) + 1):

                fig.add_trace(go.Scatter3d(
                    x=[x + window * 2 - 1],
                    y=[y - 0.08],
                    z=[floor * 3],
                    mode="markers",
                    marker=dict(
                        size=5,
                        color="#315C78",
                        symbol="square"
                    ),
                    showlegend=False,
                    hoverinfo="skip"
                ))

        # Building name

        fig.add_trace(go.Scatter3d(
            x=[x + w / 2],
            y=[y + d / 2],
            z=[h + 2],
            mode="text",
            text=[b["name"]],
            textfont=dict(
                size=10,
                color="#173B67"
            ),
            showlegend=False,
            hoverinfo="skip"
        ))

    # ---------- CAMPUS GROUND ----------

    fig3d.add_trace(go.Mesh3d(
        x=[0, 100, 100, 0],
        y=[0, 0, 70, 70],
        z=[0, 0, 0, 0],
        i=[0, 0],
        j=[1, 2],
        k=[2, 3],
        color="#A9D6A0",
        name="Campus Ground",
        showscale=False,
        hoverinfo="skip"
    ))

    # ---------- CAMPUS ROADS ----------

    road_color = "#858585"

    # Main north-south road
    fig3d.add_trace(go.Scatter3d(
        x=[48, 48],
        y=[0, 70],
        z=[0.2, 0.2],
        mode="lines",
        line=dict(color=road_color, width=18),
        name="Main Campus Road"
    ))

    # East-west road
    fig3d.add_trace(go.Scatter3d(
        x=[0, 100],
        y=[35, 35],
        z=[0.2, 0.2],
        mode="lines",
        line=dict(color=road_color, width=15),
        name="Cross Campus Road"
    ))

    # North entrance connection
    fig3d.add_trace(go.Scatter3d(
        x=[48, 48],
        y=[70, 75],
        z=[0.2, 0.2],
        mode="lines",
        line=dict(color="#777777", width=14),
        name="Front Gate Road"
    ))

    # ---------- BUILD ALL BUILDINGS ----------

    for b in campus_buildings:
        add_building(fig3d, b)

    # ---------- PLAYGROUND ----------

    fig3d.add_trace(go.Mesh3d(
        x=[2, 38, 38, 2],
        y=[43, 43, 68, 68],
        z=[0.15] * 4,
        i=[0, 0],
        j=[1, 2],
        k=[2, 3],
        color="#B68B62",
        name="CIT Playground",
        showscale=False
    ))

    fig3d.add_trace(go.Scatter3d(
        x=[20],
        y=[55],
        z=[1],
        mode="text",
        text=["CIT PLAYGROUND"],
        textfont=dict(size=13, color="white"),
        showlegend=False
    ))

    # ---------- SPORTS COURT ----------

    # Basketball court

    fig3d.add_trace(go.Mesh3d(
        x=[78, 94, 94, 78],
        y=[5, 5, 16, 16],
        z=[0.3] * 4,
        i=[0, 0],
        j=[1, 2],
        k=[2, 3],
        color="#C87557",
        name="Basketball Court",
        showscale=False
    ))

    fig3d.add_trace(go.Scatter3d(
        x=[78, 94, 94, 78, 78],
        y=[5, 5, 16, 16, 5],
        z=[0.4] * 5,
        mode="lines",
        line=dict(color="white", width=4),
        showlegend=False
    ))

    # Football / sports ground

    fig3d.add_trace(go.Mesh3d(
        x=[63, 95, 95, 63],
        y=[2, 2, 10, 10],
        z=[0.25] * 4,
        i=[0, 0],
        j=[1, 2],
        k=[2, 3],
        color="#8DBA77",
        name="Sports Ground",
        showscale=False
    ))

    # ---------- TREES ----------

    tree_x = [
        2, 7, 15, 24, 37,
        52, 75, 97, 97, 80,
        60, 43, 20, 3, 10, 90
    ]

    tree_y = [
        38, 40, 40, 40, 40,
        43, 43, 43, 24, 22,
        12, 8, 7, 25, 65, 65
    ]

    fig3d.add_trace(go.Scatter3d(
        x=tree_x,
        y=tree_y,
        z=[2] * len(tree_x),
        mode="markers",
        marker=dict(
            size=12,
            color="#247A3D",
            symbol="circle"
        ),
        name="Campus Trees"
    ))

    # ---------- CAMPUS ENTRANCE ----------

    fig3d.add_trace(go.Scatter3d(
        x=[48],
        y=[72],
        z=[3],
        mode="text",
        text=["MAIN GATE"],
        textfont=dict(size=13, color="#173B67"),
        showlegend=False
    ))

    # ---------- 3D VIEW SETTINGS ----------

    fig3d.update_layout(
        template="plotly_white",
        height=750,
        margin=dict(l=0, r=0, t=20, b=0),
        paper_bgcolor="#F5F8FC",
        showlegend=False,

        scene=dict(
            bgcolor="#F5F8FC",

            xaxis=dict(
                visible=False,
                range=[-5, 105]
            ),

            yaxis=dict(
                visible=False,
                range=[-5, 78]
            ),

            zaxis=dict(
                visible=False,
                range=[0, 28]
            ),

            aspectmode="data",

            camera=dict(
                eye=dict(x=1.5, y=-1.8, z=1.3)
            )
        )
    )

    st.plotly_chart(
        fig3d,
        use_container_width=True,
        config={
            "scrollZoom": True,
            "displayModeBar": True,
            "responsive": True
        }
    )

    st.subheader("🏢 Explore Campus Buildings")

    selected_building = st.selectbox(
        "Select a building",
        [b["name"] for b in campus_buildings]
    )

    selected_data = next(
        b for b in campus_buildings
        if b["name"] == selected_building
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Building Width", f'{selected_data["w"]} units')
    c2.metric("Building Depth", f'{selected_data["d"]} units')
    c3.metric("Building Height", f'{selected_data["h"]} units')

    st.info(
        "CampusTwin 3D Version 1.0: "
        "Approximate campus layout based on provided satellite "
        "screenshots and hand-drawn references. "
        "Building identities, dimensions and positions need verification."
    )

# ---------- RESOURCE MONITORING ----------
elif page == "Resource Monitoring":
    st.subheader("⚡ Smart Resource Monitoring")

    selected = st.selectbox(
        "Select Building",
        list(buildings.keys())
    )

    data = buildings[selected]

    c1, c2 = st.columns(2)
    c1.metric("⚡ Electricity Consumption", f'{data["electricity"]} kWh')
    c2.metric("💧 Water Consumption", f'{data["water"]} Litres')

    st.divider()

    st.subheader("🚨 Energy Alert")

    if data["electricity"] > 400:
        st.warning("High electricity consumption! Energy saving recommended.")
    else:
        st.success("Electricity consumption is within the demo limit.")

    st.subheader("📈 Resource Comparison")

    resource = st.selectbox(
        "Choose resource",
        ["Electricity", "Water"]
    )

    key = "electricity" if resource == "Electricity" else "water"

    fig = go.Figure(go.Bar(
        x=list(buildings.keys()),
        y=[b[key] for b in buildings.values()],
        marker_color="#34d399"
    ))

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1120",
        plot_bgcolor="#111c30",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption("All values are simulated demonstration data.")

elif page == "AI Assistant":

    st.title("🤖 CampusTwin AI Assistant")
    st.write("Your intelligent campus chatbot")

    # Store conversation history
    if "campus_chat_history" not in st.session_state:
        st.session_state.campus_chat_history = []

    # Display previous messages
    for message in st.session_state.campus_chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    prompt = st.chat_input("Ask me about your campus...")

    if prompt:

        st.session_state.campus_chat_history.append(
            {"role": "user", "content": prompt}
        )

        with st.chat_message("user"):
            st.markdown(prompt)

       
        try:
            campus_data = str(buildings)

            messages = [
                {
                    "role": "system",
                    "content": f"""
                    You are CampusTwin AI, a smart college campus assistant.

                    Campus information:
                    {campus_data}

                    These are simulated demonstration readings,
                    not real sensor readings.

                    Answer questions about electricity,
                    water and student facilities.

                    Be friendly and helpful.
                    """
                }
            ]

            for m in st.session_state.campus_chat_history[-10:]:
                messages.append({
                    "role": m["role"],
                    "content": m["content"]
                })

            payload = {
                "model": "qwen2.5:1.5b",
                "messages": messages,
                "stream": False
            }

            request = urllib.request.Request(
                "http://localhost:11434/api/chat",
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"}
            )

            with urllib.request.urlopen(request, timeout=180) as response:
                result = json.loads(response.read().decode("utf-8"))

            answer = result["message"]["content"]

        
        except Exception:
            answer = (
                "🤖 CampusTwin AI is available when running CampusTwin "
                "locally with Ollama installed.\n\n"
                "The public website cannot access Ollama running on your "
                "personal laptop. Please run the project locally to use "
                "the AI chatbot.\n\n"
                "All other CampusTwin features are available on the public website!"
            )



        st.session_state.campus_chat_history.append(
            {"role": "assistant", "content": answer}
        )

        with st.chat_message("assistant"):
            st.markdown(answer)

elif page == "AI Smart Alerts":
    st.header("🤖 AI Smart Alert System")

    st.write(
        "CampusTwin analyses simulated electricity readings "
        "and identifies buildings with unusually high consumption."
    )

    alert_data = []

    for building, details in buildings.items():
        usage = details["electricity"]

        if usage >= 400:
            status = "High Consumption"
            recommendation = "Check unnecessary electrical usage"
        elif usage >= 300:
            status = "Moderate Consumption"
            recommendation = "Monitor electricity usage"
        else:
            status = "Normal"
            recommendation = "Consumption is within demo limits"

        alert_data.append({
            "Building": building,
            "Electricity (kWh)": usage,
            "AI Status": status,
            "Recommendation": recommendation
        })

    alert_df = pd.DataFrame(alert_data)

    high_count = sum(
        1 for item in alert_data
        if item["AI Status"] == "High Consumption"
    )

    col1, col2 = st.columns(2)
    col1.metric("Buildings Analysed", len(buildings))
    col2.metric("High Usage Alerts", high_count)

    st.subheader("📊 AI Analysis Report")
    st.dataframe(alert_df, use_container_width=True)

    st.subheader("⚡ Electricity Usage Analysis")
    st.bar_chart(
        alert_df.set_index("Building")["Electricity (kWh)"]
    )

    if high_count > 0:
        st.warning(
            f"AI Alert: {high_count} building(s) have high "
            "electricity consumption in this demo."
        )
    else:
        st.success("All buildings are within demo limits.")

    st.caption(
        "Demonstration only: rule-based analysis of simulated readings, "
        "not a trained AI model or live sensor data."
    )
# ---------- FOOTER ----------
st.divider()
st.caption("CampusTwin AI | BTech Project | Prototype using simulated data")





st.divider()

st.header("🤖 AI Smart Alert System")

st.write(
    "CampusTwin analyses simulated electricity readings "
    "and identifies buildings with unusually high consumption."
)

import pandas as pd

alert_data = []

for building, details in buildings.items():
    usage = details["electricity"]

    if usage >= 400:
        status = "High Consumption"
        recommendation = "Check unnecessary electrical usage"
    elif usage >= 300:
        status = "Moderate Consumption"
        recommendation = "Monitor electricity usage"
    else:
        status = "Normal"
        recommendation = "Consumption is within demo limits"

    alert_data.append({
        "Building": building,
        "Electricity (kWh)": usage,
        "AI Status": status,
        "Recommendation": recommendation
    })

alert_df = pd.DataFrame(alert_data)

high_count = sum(
    1 for item in alert_data
    if item["AI Status"] == "High Consumption"
)

col1, col2 = st.columns(2)

col1.metric("Buildings Analysed", len(buildings))
col2.metric("High Usage Alerts", high_count)

st.subheader("📊 AI Analysis Report")

st.dataframe(alert_df, use_container_width=True)

st.subheader("⚡ Electricity Usage Analysis")

st.bar_chart(
    alert_df.set_index("Building")["Electricity (kWh)"]
)

if high_count > 0:
    st.warning(
        f"AI Alert: {high_count} building(s) have high "
        "electricity consumption in this demo."
    )
else:
    st.success("All buildings are within demo limits.")

st.caption(
    "Demonstration only: rule-based analysis of simulated readings, "
    "not a trained AI model or live sensor data."
)



st.divider()

st.header("🏆 Campus Energy Efficiency Score")

total_usage = sum(
    details["electricity"]
    for details in buildings.values()
)

maximum_demo_usage = 2000

efficiency_score = max(
    0,
    min(100, round(
        (1 - total_usage / maximum_demo_usage) * 100
    ))
)

st.metric(
    "Campus Efficiency Score",
    f"{efficiency_score}/100"
)

if efficiency_score >= 70:
    st.success("Good demonstration efficiency!")
elif efficiency_score >= 40:
    st.warning("Moderate efficiency. More monitoring is recommended.")
else:
    st.error("Low efficiency in this demonstration.")

st.caption(
    "Illustrative score based on simulated electricity readings "
    "and a fixed demo benchmark. It is not a measured campus rating."
)



import random

st.divider()

st.header("🌐 Live Campus Simulation")

st.write(
    "Generate simulated campus activity and resource readings."
)

if st.button("🔄 Generate New Campus Simulation"):

    simulated_students = {
        name: random.randint(30, 400)
        for name in buildings
    }

    simulated_electricity = {
        name: random.randint(100, 600)
        for name in buildings
    }

    total_students = sum(simulated_students.values())
    total_electricity = sum(simulated_electricity.values())

    st.subheader("📊 Current Campus Activity")

    col1, col2 = st.columns(2)

    col1.metric("Estimated Students", total_students)
    col2.metric("Electricity Usage", f"{total_electricity} kWh")

    simulation_df = pd.DataFrame({
        "Building": list(buildings.keys()),
        "Students": list(simulated_students.values()),
        "Electricity (kWh)": list(simulated_electricity.values())
    })

    st.subheader("🏢 Building-wise Simulation")

    st.dataframe(simulation_df, use_container_width=True)

    st.subheader("⚡ Simulated Electricity Usage")

    st.bar_chart(
        simulation_df.set_index("Building")["Electricity (kWh)"]
    )

    high_usage = [
        name for name, usage in simulated_electricity.items()
        if usage >= 450
    ]

    if high_usage:
        st.warning(
            "High electricity usage detected in: "
            + ", ".join(high_usage)
        )
    else:
        st.success("No high electricity usage detected.")

    st.caption("All simulation values are randomly generated demo data.")

else:
    st.info("Click the button to generate a new campus simulation.")


