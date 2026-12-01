
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Task": [
        "Sign in",
        "Add device",
        "Security scan",
        "Guided fix",
        "Remove device",
        "Review alerts"
    ],
    "Mean Time (min)": [
        0.42, 1.14, 0.32, 2.56, 1.47, 1.28
    ],
    "Completion (out of 5)": [
        5, 5, 5, 4, 5, 5
    ],
    "Mean Errors": [
        0, 0.6, 0.2, 0.8, 0.4, 0
    ],
    "Ease of Use": [
        5, 4, 5, 3.8, 4, 5
    ]
}

df = pd.DataFrame(data)

print("Mean task time:",
      df["Mean Time (min)"].mean())

print("Standard deviation for task time:",
      df["Mean Time (min)"].std())

print("Mean Errors:",
      df["Mean Errors"].mean())

print("Standard deviation for ease of use:",
      df["Ease of Use"].std())

df.plot(
    x="Task",
    y="Mean Time (min)",
    kind="bar",
    legend=False
)

plt.title("CyberIQ Simulated Task Completion Time")
plt.ylabel("Mean Time (minutes)")
plt.xlabel("Usability Test Task")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.show()
