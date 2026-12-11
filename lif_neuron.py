# AI DEVELOPMENT LOG
#
# Copilot Prompt 1: I am a beginner Python student taking an introductory computer science course. For my final project, I want to create a single-neuron simulator based on the leaky integrate-and-fire (LIF) model.
#
# Copilot Prompt 2: Add a firing threshold of -55 mV and a reset potential of -70 mV. Record the times at which the neuron fires and reset its voltage after each spike.
#
# Copilot Prompt 3: The current implementation of my LIF neuron simulator looks good. Now I want to add the ability for the neuron to fire action potentials.
#
# Copilot Prompt 4: Now that the LIF neuron simulation successfully generates spikes, I want to visualize the results using Matplotlib.
#
# Copilot Prompt 5: I want to improve my existing LIF neuron simulator by allowing the user to choose the input current.
#
# One problem or bug I encountered: At first, the code used a fixed input current. I wanted to add a feature that allowed the user to input different currents and compare their outputs. 
#
# How I fixed it: I asked Copilot to allow the user to choose the neuron's input current. Then I tested different current values, manually calculated the expected results, and confirmed that the program output the right numbers. 
#
# One change I made myself without Copilot: I added a line that calculated the average firing rate (in Hz) by dividing the total number of spikes by the total time of the simulation (in s). 
#
# One feature of my project that I am most proud of: I'm most proud of the fact that this program captures the basic principles of neuronal behavior using simple and intuitive code. It's a wonderful representation of the power of programming. 
#
#
# FOUR SHORT QUESTIONS
#
# 1. My program simulates the behavior of a single neuron using the LIF model. It has a resting potential of -70 mV and at -55 mV the neuron fires. The program lets the user enter different input currents and observe the resulting membrane potential, spike times, and average firing rate over 50 ms (0.05 s). And, along with those calculations, the program also generates a PNG of a graph showing the neuron's electrical activity over time.
#
# 2. One of the most important functions is "update_voltage()". It calculates the change in membrane potential at each time step based on the LIF differential equation. It takes six numerical inputs (most of which remain constant) and returns the updated membrane potential. Another critical function is "simulate()". This repeatedly calls the “update_voltage()” function over a duration of 50 ms. It recognizes when the neuron reaches or exceeds the firing threshold of -55 mV, records the spike time, and resets its membrane potential back to -70 mV.
# 
# 3. The original framework that Copilot built had a fixed input current, which obviously limits the scope and ability of this project. Its potential strength lies in the comparison of different currents' outputs (electrical activity). So I asked Copilot to add a feature that lets users input their own current values. I then tested the program by running the code with various input currents and observing the outputs.
#
# 4. Copilot helped me the most by generating a simple coding framework that I could build upon and understand easily. It was also helpful in translating the LIF equation into usable code. The equation has a lot of variables and I wanted to be sure I properly captured them all, as well as their relationships to each other. 
#


import math

import matplotlib.pyplot as plt


V_THRESHOLD = -55.0


def update_voltage(voltage, v_rest, r_m, current, tau_m, dt):
    """Return the membrane voltage after one time step of the LIF equation."""
    voltage_change = (dt / tau_m) * (
        -(voltage - v_rest) + r_m * current
    )
    return voltage + voltage_change


def get_input_current():
    """Ask for a finite input current in nanoamperes."""
    while True:
        try:
            current = float(input("Enter the input current (nA): "))
            if math.isfinite(current):
                return current
            print("Please enter a finite number, such as 2.0.")
        except ValueError:
            print("Please enter a number, such as 2.0.")


def simulate(current):
    """Simulate membrane voltage over time using fixed parameters."""
    v_rest = -70.0
    v_reset = -70.0
    r_m = 10.0
    tau_m = 10.0
    dt = 0.1
    duration = 50.0

    voltage = v_rest
    times = [0.0]
    voltages = [voltage]
    spike_times = []
    steps = int(duration / dt)

    for step in range(steps):
        voltage = update_voltage(voltage, v_rest, r_m, current, tau_m, dt)
        time = (step + 1) * dt

        # Record the spike time and reset the voltage when threshold is reached.
        if voltage >= V_THRESHOLD:
            spike_times.append(time)
            voltage = v_reset

        times.append(time)
        voltages.append(voltage)

    return times, voltages, spike_times


def plot_results(times, voltages, spike_times, current):
    """Plot the voltage trace and save it as an image."""
    plt.figure(figsize=(10, 5))
    plt.plot(times, voltages, label="Membrane potential")
    plt.axhline(
        y=V_THRESHOLD,
        color="red",
        linestyle="--",
        label="Firing threshold",
    )
    plt.scatter(
        spike_times,
        [V_THRESHOLD] * len(spike_times),
        color="black",
        marker="x",
        label="Spike",
        zorder=3,
    )
    plt.xlabel("Time (ms)")
    plt.ylabel("Membrane Potential (mV)")
    plt.title(f"LIF Neuron Simulation (Input Current: {current:g} nA)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("neuron_simulation.png")
    plt.close()


if __name__ == "__main__":
    current = get_input_current()
    times, voltages, spike_times = simulate(current)
    print("Time (ms)\tMembrane potential (mV)")

    for index in range(0, len(times), 100):
        print(f"{times[index]:.1f}\t\t{voltages[index]:.2f}")

    print(f"\nTotal spikes: {len(spike_times)}")
    firing_rate = len(spike_times) / (times[-1] / 1000)
    print(f"Average firing rate: {firing_rate:.2f} Hz")
    print("Spike times (ms):")
    if spike_times:
        for spike_time in spike_times:
            print(f"- {spike_time:.1f}")
    else:
        print("None")

    plot_results(times, voltages, spike_times, current)
