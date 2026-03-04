import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import json

st.title("FaceData - Social Graph")

# Initialize graph
if "graph" not in st.session_state:
    G = nx.Graph()

    users = {
        "Alicia": {"city": "Madrid", "interest": "Music"},
        "Bob": {"city": "Barcelona", "interest": "Sports"},
        "Carlos": {"city": "Sevilla", "interest": "Technology"},
        "Diana": {"city": "Valencia", "interest": "Music"},
        "Edu": {"city": "Bilbao", "interest": "Sports"}
    }

    for u, attrs in users.items():
        G.add_node(u, **attrs)

    st.session_state.graph = G

G = st.session_state.graph

# -----------------------
# SIDEBAR - ADD USER
# -----------------------

st.sidebar.header("Add User")

name = st.sidebar.text_input("Name")
city = st.sidebar.text_input("City")
interest = st.sidebar.selectbox(
    "Interest",
    ["Music", "Sports", "Technology", "Cinema"]
)

if st.sidebar.button("Add User"):

    if name not in G.nodes:
        G.add_node(name, city=city, interest=interest)
        st.sidebar.success("User added")

# -----------------------
# SIDEBAR - ADD FRIENDSHIP
# -----------------------

st.sidebar.header("Create Friendship")

users = list(G.nodes)

u1 = st.sidebar.selectbox("User 1", users)
u2 = st.sidebar.selectbox("User 2", users)

if st.sidebar.button("Connect Users"):

    if u1 != u2:
        G.add_edge(u1, u2)
        st.sidebar.success("Friendship created")

# -----------------------
# GRAPH VISUALIZATION
# -----------------------

st.header("Social Graph")

color_map = []

for node in G.nodes:

    interest = G.nodes[node]["interest"]

    if interest == "Music":
        color_map.append("blue")
    elif interest == "Sports":
        color_map.append("green")
    elif interest == "Technology":
        color_map.append("orange")
    else:
        color_map.append("purple")

fig, ax = plt.subplots()

nx.draw(
    G,
    with_labels=True,
    node_color=color_map,
    node_size=1200,
    font_size=10,
    ax=ax
)

st.pyplot(fig)

# -----------------------
# RECOMMENDATIONS
# -----------------------

st.header("Friend Recommendations")

target = st.selectbox("Choose user", list(G.nodes))

recommendations = []

for friend in G.neighbors(target):

    for friend_of_friend in G.neighbors(friend):

        if friend_of_friend != target and not G.has_edge(target, friend_of_friend):

            if G.nodes[friend_of_friend]["interest"] == G.nodes[target]["interest"]:
                recommendations.append(friend_of_friend)

if recommendations:

    st.write("Suggested friends:")
    for r in set(recommendations):
        st.write(f"{r} (same interest: {G.nodes[r]['interest']})")

else:
    st.write("No suitable recommendations.")

# -----------------------
# EXPORT JSON
# -----------------------

st.header("Export Network")

if st.button("Export Network"):

    data = {
        "nodes": [
            {"id": n, **G.nodes[n]} for n in G.nodes
        ],
        "edges": list(G.edges)
    }

    json_data = json.dumps(data, indent=2)

    st.download_button(
        label="Download JSON",
        data=json_data,
        file_name="network.json",
        mime="application/json"
    )

st.write(
"JSON is better than CSV for networks because it can represent nodes "
"with attributes and their relationships in a hierarchical structure."
)