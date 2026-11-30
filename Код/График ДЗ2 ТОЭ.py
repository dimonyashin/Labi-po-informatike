import matplotlib.pyplot as plt
import numpy as np

# Данные токов
I1 = 14.921 - 1.896j
I2 = 21.959 + 12.506j
I3 = 7.038 + 14.402j
I4 = -0.589 + 11.334j
I5 = 22.548 + 1.172j

# Данные потенциалов
phi_A = 0 + 0j
phi_B = 155.56 + 155.56j
phi_C = 86.04 + 166.94j
phi_D = 42.21 - 20.57j
phi_E = -229.24 + 172.09j
phi_F = 0 + 0j
phi_G = 81.49 - 89.55j
phi_H = -98.89 - 98.93j

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

# Векторная диаграмма токов
ax1.set_title('Векторная диаграмма токов', fontsize=14, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.axhline(y=0, color='k', linewidth=0.8)
ax1.axvline(x=0, color='k', linewidth=0.8)

currents = {'I₁': I1, 'I₂': I2, 'I₃': I3, 'I₄': I4, 'I₅': I5}
colors = ['blue', 'red', 'green', 'orange', 'purple']

for (name, current), color in zip(currents.items(), colors):
    ax1.quiver(0, 0, current.real, current.imag, 
              angles='xy', scale_units='xy', scale=1, 
              color=color, width=0.008)
    ax1.annotate(name, 
                xy=(current.real, current.imag),
                xytext=(current.real * 1.15, current.imag * 1.15),
                fontsize=11, fontweight='bold', color=color)

ax1.set_xlabel('Действительная часть (А)', fontsize=11)
ax1.set_ylabel('Мнимая часть (А)', fontsize=11)
ax1.set_aspect('equal')
ax1.legend([f'{name}: {abs(curr):.2f} А, {np.degrees(np.angle(curr)):.1f}°' 
           for name, curr in currents.items()], loc='upper left', fontsize=8)

# Топографическая диаграмма
ax2.set_title('Топографическая диаграмма напряжений', fontsize=14, fontweight='bold')
ax2.grid(True, alpha=0.3)
ax2.axhline(y=0, color='k', linewidth=0.8)
ax2.axvline(x=0, color='k', linewidth=0.8)

potentials = {'A': phi_A, 'B': phi_B, 'C': phi_C, 'D': phi_D, 
              'E': phi_E, 'F': phi_F, 'G': phi_G, 'H': phi_H}

for node_name, potential in potentials.items():
    ax2.plot(potential.real, potential.imag, 'ko', markersize=8)
    ax2.annotate(f'φ{node_name}', 
                xy=(potential.real, potential.imag),
                xytext=(potential.real + 10, potential.imag + 10),
                fontsize=10, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))

connections = [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'E'),
              ('E', 'F'), ('F', 'G'), ('G', 'H'), ('H', 'A')]

for start, end in connections:
    if start in potentials and end in potentials:
        ax2.plot([potentials[start].real, potentials[end].real],
                [potentials[start].imag, potentials[end].imag],
                'b-', linewidth=1.5, alpha=0.6)

ax2.set_xlabel('Действительная часть (В)', fontsize=11)
ax2.set_ylabel('Мнимая часть (В)', fontsize=11)
ax2.set_aspect('equal')

plt.tight_layout()
plt.show()