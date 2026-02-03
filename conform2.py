import matplotlib.pyplot as plt

# Datos estimados con fines didácticos
# Último punto coincide con el valor experimental real
reduccion = [10, 20, 30, 40, 47.6]        # %
longitud_final = [32.2, 32.8, 33.2, 33.5, 33.8]  # mm

plt.figure()
plt.plot(reduccion, longitud_final, marker='o')
plt.xlabel("Reducción (%)")
plt.ylabel("Longitud final (mm)")
plt.title("Longitud final vs Reducción (estimación teórica)")
plt.grid(True)
plt.show()