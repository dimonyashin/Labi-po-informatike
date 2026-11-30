import matplotlib.pyplot as plt
import numpy as np

# Исходные данные
E1 = 220  # В (действующее значение)
E2 = 140  # В (действующее значение)
f = 50    # Гц
omega = 2 * np.pi * f  # 314.16 рад/с
alpha = np.pi / 4  # начальная фаза E1

# Амплитуды ЭДС
E1m = E1 * np.sqrt(2)  # ~311 В
E2m = E2 * np.sqrt(2)  # ~198 В

# Комплексные токи (действующие значения)
I1 = 14.921 - 1.896j
I2 = 21.959 + 12.506j
I3 = 7.038 + 14.402j
I4 = -0.589 + 11.334j
I5 = 22.548 + 1.172j

# Амплитуды и фазы токов
currents = {
    'I₁': I1,
    'I₂': I2,
    'I₃': I3,
    'I₄': I4,
    'I₅': I5
}

# Временной массив (один период)
T = 1 / f  # 0.02 с = 20 мс
t = np.linspace(0, T, 1000)

# Мгновенные значения ЭДС
e1 = E1m * np.sin(omega * t + alpha)
e2 = E2m * np.sin(omega * t + alpha)  

# Создаем график с двумя осями Y
fig, ax1 = plt.subplots(figsize=(14, 7))

# Ось для напряжений (левая)
ax1.set_xlabel('Время t (мс)', fontsize=12)
ax1.set_ylabel('Напряжение e(t), В', fontsize=12, color='red')
ax1.plot(t * 1000, e1, 'r-', linewidth=2, label=f'e₁(t) = {E1m:.1f}·sin(ωt + π/4)')
ax1.plot(t * 1000, e2, 'r--', linewidth=2, label=f'e₂(t) = {E2m:.1f}·sin(ωt)')
ax1.tick_params(axis='y', labelcolor='red')
ax1.grid(True, alpha=0.3)
ax1.set_xlim(0, T * 1000)
ax1.set_ylim(-350, 350)

# Ось для токов (правая)
ax2 = ax1.twinx()
ax2.set_ylabel('Ток i(t), А', fontsize=12, color='blue')

colors = ['blue', 'green', 'orange', 'purple', 'brown']
current_labels = []

for (name, I_complex), color in zip(currents.items(), colors):
    I_m = abs(I_complex) * np.sqrt(2)  # амплитуда
    phi = np.angle(I_complex)  # фаза в радианах
    i_t = I_m * np.sin(omega * t + phi)
    ax2.plot(t * 1000, i_t, color=color, linewidth=1.5, 
             label=f'{name}(t) = {I_m:.1f}·sin(ωt + {np.degrees(phi):.1f}°)')
    current_labels.append(f'{name}: {I_m:.1f} А')

ax2.tick_params(axis='y', labelcolor='blue')
ax2.set_ylim(-40, 40)

# Легенды
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper right', fontsize=9)

ax1.set_title('Мгновенные значения ЭДС и токов', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.show()

# Вывод параметров
print("=== ПАРАМЕТРЫ СИГНАЛОВ ===\n")
print(f"Частота: f = {f} Гц")
print(f"Угловая частота: ω = {omega:.2f} рад/с")
print(f"Период: T = {T*1000:.1f} мс\n")

print("ЭДС:")
print(f"  E₁: амплитуда = {E1m:.1f} В, фаза = {np.degrees(alpha):.1f}°")
print(f"  E₂: амплитуда = {E2m:.1f} В, фаза = 0°\n")

print("Токи:")
for name, I_complex in currents.items():
    I_m = abs(I_complex) * np.sqrt(2)
    phi = np.degrees(np.angle(I_complex))
    print(f"  {name}: амплитуда = {I_m:.2f} А, фаза = {phi:.1f}°")