
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("⚡ Circuit Response Explorer")
st.write("A simple study of RL, RC and RLC circuits.")

experiment = st.selectbox(
    "Choose Experiment",
    ["Free Response", "Step Response", "RLC Circuits"]
)

R = st.number_input("Resistance (Ω)", value=50.0, min_value=1.0)
L = 0.01
C = 47e-6
V = 5

t = np.linspace(0, 0.05, 500)

if experiment == "Free Response":
    circuit = st.selectbox("Circuit", ["RL", "RC"])

    if circuit == "RL":
        tau = L / R
        y = np.exp(-t / tau)
        label = "Current"

    else:
        tau = R * C
        y = V * np.exp(-t / tau)
        label = "Voltage"

elif experiment == "Step Response":
    circuit = st.selectbox("Circuit", ["RL", "RC"])

    if circuit == "RL":
        tau = L / R
        y = (V / R) * (1 - np.exp(-t / tau))
        label = "Current"

    else:
        tau = R * C
        y = V * (1 - np.exp(-t / tau))
        label = "Voltage"

else:
    circuit = st.selectbox("Circuit", ["Series RLC", "Parallel RLC"])
    w0 = 1 / np.sqrt(L * C)

    if circuit == "Series RLC":
        alpha = R / (2 * L)
    else:
        alpha = 1 / (2 * R * C)

    zeta = alpha / w0
    y = np.exp(-alpha * t) * np.cos(w0 * np.sqrt(abs(1-zeta**2)) * t)
    label = "Normalized Response"

    st.write("Damping Ratio:", round(zeta, 3))

st.write("Time Constant:", round(tau, 5) if experiment != "RLC Circuits" else "N/A")

fig, ax = plt.subplots()
ax.plot(t, y)
ax.set_xlabel("Time (seconds)")
ax.set_ylabel(label)
ax.set_title(experiment)
ax.grid()
st.pyplot(fig)

st.success("Simulation completed!")
