# 🐝 PSO – Particle Swarm Optimization (3D Simulation)

This project demonstrates a **3D Particle Swarm Optimization (PSO)** simulation, where particles explore a search space defined by **x, y, z coordinates** to find the global optimum of a mathematical objective function.

The simulation visualizes how particles move, learn, and converge over time using swarm intelligence principles inspired by nature.

---

## 🚀 What is Particle Swarm Optimization?

Particle Swarm Optimization (PSO) is a **population-based optimization algorithm** inspired by the collective behavior of birds flocking or fish schooling.

Each particle:
- Represents a **candidate solution**
- Has a **position** `(x, y, z)` and a **velocity**
- Updates its movement based on:
  - Its own best experience
  - The swarm’s global best experience

---

## 📐 Mathematical Model

### 🔹 Position Vector
Each particle is defined in 3D space as:

\[
\mathbf{x}_i = (x_i, y_i, z_i)
\]

---

### 🔹 Velocity Update Equation
At each iteration, the velocity of a particle is updated using:

\[
\mathbf{v}_i(t+1) =
w \cdot \mathbf{v}_i(t)
+ c_1 r_1 \left(\mathbf{pbest}_i - \mathbf{x}_i(t)\right)
+ c_2 r_2 \left(\mathbf{gbest} - \mathbf{x}_i(t)\right)
\]

Where:
- \( w \) → inertia weight  
- \( c_1 \) → cognitive coefficient  
- \( c_2 \) → social coefficient  
- \( r_1, r_2 \in [0,1] \) → random values  
- \( pbest \) → particle’s best position  
- \( gbest \) → swarm’s global best position  

---

### 🔹 Position Update Equation

\[
\mathbf{x}_i(t+1) = \mathbf{x}_i(t) + \mathbf{v}_i(t+1)
\]

---

## 🎯 Objective Function

The swarm searches for the minimum (or maximum) of a predefined **3D objective function**:

\[
f(x, y, z)
\]

This function can be easily modified to test different optimization landscapes such as:
- Sphere function
- Rastrigin function
- Custom 3D surfaces

---

## 🧠 Algorithm Flow

1. Initialize particles with random positions and velocities
2. Evaluate fitness for each particle
3. Update personal best (`pbest`)
4. Update global best (`gbest`)
5. Update velocities and positions
6. Repeat until convergence or max iterations reached

---

## 📊 Visualization

- Real-time **3D particle movement**
- Clear visualization of convergence behavior
- Global best position highlighted
- Ideal for understanding swarm dynamics intuitively

---

## 🛠 Technologies Used

- Python
- NumPy
- Matplotlib (3D visualization)

---

## 📌 Why This Project?

✔ Visual understanding of PSO  
✔ Clean mathematical implementation  
✔ Easy to extend to higher dimensions  
✔ Educational and research-friendly  

---

## 📈 Possible Extensions

- Constraint handling  
- Dynamic inertia weight  
- Hybrid PSO variants  
- Performance comparison with GA / DE  

---

## 👤 Author

Developed by **cout19**

---

⭐ If you find this project useful, consider giving it a star!
