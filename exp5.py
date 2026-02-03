import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox
import math
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib.animation as animation

class PSO_EquationSolver:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("PSO Denklem Çözücü - x² + 2x - 3 = 0")
        self.root.geometry("1200x800")
        self.setup_ui()
        self.animation_data = []
        
    def setup_ui(self):
        # Başlık
        title_label = tk.Label(self.root, text="PSO ile Denklem Çözümü: x² + 2x - 3 = 0", 
                              font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        left_frame = tk.Frame(main_frame)
        left_frame.pack(side="left", fill="y", padx=5)
        
        input_frame = tk.LabelFrame(left_frame, text="PSO Parametreleri", font=("Arial", 10, "bold"))
        input_frame.pack(pady=10, fill="x", padx=5)
        
        tk.Label(input_frame, text="Parçacık Sayısı:", font=("Arial", 9)).grid(row=0, column=0, sticky="w", pady=3)
        self.particle_count = tk.Entry(input_frame, width=10)
        self.particle_count.insert(0, "3")
        self.particle_count.grid(row=0, column=1, pady=3, padx=5)
        
        tk.Label(input_frame, text="Maksimum İterasyon:", font=("Arial", 9)).grid(row=1, column=0, sticky="w", pady=3)
        self.max_iter = tk.Entry(input_frame, width=10)
        self.max_iter.insert(0, "50")
        self.max_iter.grid(row=1, column=1, pady=3, padx=5)
        
        tk.Label(input_frame, text="Bilişsel Katsayı (c1):", font=("Arial", 9)).grid(row=2, column=0, sticky="w", pady=3)
        self.c1 = tk.Entry(input_frame, width=10)
        self.c1.insert(0, "2.0")
        self.c1.grid(row=2, column=1, pady=3, padx=5)
        
        tk.Label(input_frame, text="Sosyal Katsayı (c2):", font=("Arial", 9)).grid(row=3, column=0, sticky="w", pady=3)
        self.c2 = tk.Entry(input_frame, width=10)
        self.c2.insert(0, "2.0")
        self.c2.grid(row=3, column=1, pady=3, padx=5)
        
        tk.Label(input_frame, text="Atalet Ağırlığı (w):", font=("Arial", 9)).grid(row=4, column=0, sticky="w", pady=3)
        self.w = tk.Entry(input_frame, width=10)
        self.w.insert(0, "0.5")
        self.w.grid(row=4, column=1, pady=3, padx=5)
        
        tk.Label(input_frame, text="Manuel Parçacıklar:", font=("Arial", 9)).grid(row=5, column=0, sticky="w", pady=3)
        self.manual_particles = tk.Entry(input_frame, width=15)
        self.manual_particles.insert(0, "3,7,5")
        self.manual_particles.grid(row=5, column=1, pady=3, padx=5)
        
        button_frame = tk.Frame(left_frame)
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="PSO Çalıştır", command=self.run_pso, 
                 bg="lightblue", font=("Arial", 10), width=12).pack(pady=2)
        tk.Button(button_frame, text="Animasyonu Göster", command=self.show_animation, 
                 bg="lightgreen", font=("Arial", 10), width=12).pack(pady=2)
        tk.Button(button_frame, text="Temizle", command=self.clear_results, 
                 bg="lightcoral", font=("Arial", 10), width=12).pack(pady=2)
        tk.Button(button_frame, text="Örnek Yükle", command=self.load_example, 
                 bg="lightyellow", font=("Arial", 10), width=12).pack(pady=2)
        
        results_frame = tk.LabelFrame(left_frame, text="İterasyon Detayları", font=("Arial", 10, "bold"))
        results_frame.pack(fill="both", expand=True, pady=10)
        
        self.results_text = tk.Text(results_frame, height=20, width=40)
        self.results_text.pack(pady=5, padx=5, fill="both", expand=True)
        
        
        scrollbar = tk.Scrollbar(self.results_text)
        scrollbar.pack(side="right", fill="y")
        self.results_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.results_text.yview)
        
        right_frame = tk.Frame(main_frame)
        right_frame.pack(side="right", fill="both", expand=True, padx=5)
        
        graph_frame = tk.LabelFrame(right_frame, text="Görselleştirme", font=("Arial", 10, "bold"))
        graph_frame.pack(fill="both", expand=True, pady=10)
        
        self.fig = Figure(figsize=(8, 6), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, graph_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
        
        self.final_result = tk.Label(self.root, text="", font=("Arial", 12, "bold"), fg="blue")
        self.final_result.pack(pady=10)
    
    def equation(self, x):
        """Denklem: x² + 2x - 3"""
        return x**2 + 2*x - 3
    
    def fitness(self, x):
        """Uygunluk fonksiyonu - denklemin mutlak değeri (0'a yakın olması hedeflenir)"""
        return abs(self.equation(x))
    
    def run_pso(self):
        try:
            num_particles = int(self.particle_count.get())
            max_iter = int(self.max_iter.get())
            c1 = float(self.c1.get())
            c2 = float(self.c2.get())
            w = float(self.w.get())
            
            manual_input = self.manual_particles.get().strip()
            if manual_input:
                particles = [float(x.strip()) for x in manual_input.split(",")]
                if len(particles) != num_particles:
                    messagebox.showwarning("Uyarı", f"Manuel girilen parçacık sayısı ({len(particles)}) belirtilen parçacık sayısından ({num_particles}) farklı!")
                    num_particles = len(particles)
            else:
                particles = np.random.uniform(-10, 10, num_particles).tolist()
            
            velocities = [0] * num_particles
            pbest_positions = particles.copy()
            pbest_fitness = [self.fitness(x) for x in particles]
            
            gbest_position = particles[np.argmin(pbest_fitness)]
            gbest_fitness = min(pbest_fitness)
            
            self.animation_data = []
            self.animation_data.append({
                'iteration': 0,
                'particles': particles.copy(),
                'gbest': gbest_position,
                'fitness': [self.fitness(x) for x in particles]
            })
            
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, "=== PSO DENKLEM ÇÖZÜCÜ ===\n")
            self.results_text.insert(tk.END, f"Denklem: x² + 2x - 3 = 0\n")
            self.results_text.insert(tk.END, f"Başlangıç Parçacıkları: {[round(x, 2) for x in particles]}\n")
            self.results_text.insert(tk.END, f"Başlangıç Uygunluk Değerleri: {[round(f, 2) for f in pbest_fitness]}\n")
            self.results_text.insert(tk.END, f"İlk gbest: {round(gbest_position, 2)} (fitness: {round(gbest_fitness, 2)})\n")
            self.results_text.insert(tk.END, "-" * 50 + "\n")
            
            converged = False
            
            for iteration in range(max_iter):
                self.results_text.insert(tk.END, f"\n--- İterasyon {iteration + 1} ---\n")
                
                new_velocities = []
                for i in range(num_particles):
                    r1, r2 = 2.0, 2.0  # Örnekteki gibi sabit değerler
                    cognitive = c1 * r1 * (pbest_positions[i] - particles[i])
                    social = c2 * r2 * (gbest_position - particles[i])
                    new_velocity = w * velocities[i] + cognitive + social
                    new_velocities.append(new_velocity)
                
                velocities = new_velocities
                
                new_particles = []
                for i in range(num_particles):
                    new_position = particles[i] + velocities[i]
                    new_particles.append(new_position)
                
                particles = new_particles
                
                fitness_values = [self.fitness(x) for x in particles]
                
                for i in range(num_particles):
                    if fitness_values[i] < pbest_fitness[i]:
                        pbest_positions[i] = particles[i]
                        pbest_fitness[i] = fitness_values[i]
                
                current_best_idx = np.argmin(fitness_values)
                current_best_fitness = fitness_values[current_best_idx]
                
                if current_best_fitness < gbest_fitness:
                    gbest_position = particles[current_best_idx]
                    gbest_fitness = current_best_fitness
                
                self.animation_data.append({
                    'iteration': iteration + 1,
                    'particles': particles.copy(),
                    'gbest': gbest_position,
                    'fitness': fitness_values.copy()
                })
                
                self.results_text.insert(tk.END, f"Hızlar: {[round(v, 2) for v in velocities]}\n")
                self.results_text.insert(tk.END, f"Yeni Parçacıklar: {[round(x, 2) for x in particles]}\n")
                self.results_text.insert(tk.END, f"Uygunluk Değerleri: {[round(f, 4) for f in fitness_values]}\n")
                self.results_text.insert(tk.END, f"gbest: {round(gbest_position, 4)} (fitness: {round(gbest_fitness, 4)})\n")
                
                if gbest_fitness < 1e-6:
                    self.results_text.insert(tk.END, f"\n✓ Çözüm bulundu! Iterasyon: {iteration + 1}\n")
                    converged = True
                    break
                
                if iteration % 5 == 0:
                    self.results_text.see(tk.END)
            
            if not converged:
                self.results_text.insert(tk.END, f"\n⚠ Maksimum iterasyona ulaşıldı!\n")
            
            actual_solutions = [-3, 1]  # x² + 2x - 3 = 0 denkleminin gerçek çözümleri
            closest_solution = min(actual_solutions, key=lambda s: abs(s - gbest_position))
            
            self.final_result.config(
                text=f"BULUNAN ÇÖZÜM: x = {gbest_position:.6f} (Gerçek çözümler: -3 ve 1)\n"
                     f"Denklem sonucu: {self.equation(gbest_position):.10f}\n"
                     f"En yakın gerçek çözüm: {closest_solution} (Fark: {abs(gbest_position - closest_solution):.6f})"
            )
            
            self.plot_final_results(gbest_position, particles)
            
        except Exception as e:
            messagebox.showerror("Hata", f"Bir hata oluştu: {str(e)}")
    
    def plot_final_results(self, solution, particles):
        self.fig.clear()
        
        ax1 = self.fig.add_subplot(221)
        ax2 = self.fig.add_subplot(222)
        ax3 = self.fig.add_subplot(223)
        ax4 = self.fig.add_subplot(224)
        
        x = np.linspace(-5, 5, 400)
        y = self.equation(x)
        
        ax1.plot(x, y, 'b-', label='x² + 2x - 3', linewidth=2)
        ax1.axhline(y=0, color='k', linestyle='--', alpha=0.3)
        ax1.axvline(x=solution, color='r', linestyle='--', alpha=0.7, label=f'Bulunan çözüm: {solution:.3f}')
        ax1.plot([-3, 1], [0, 0], 'go', markersize=8, label='Gerçek çözümler')
        
        for particle in particles:
            ax1.plot(particle, self.equation(particle), 'ro', alpha=0.6, markersize=4)
        
        ax1.set_xlabel('x')
        ax1.set_ylabel('f(x)')
        ax1.set_title('Denklem ve Çözüm')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        particle_colors = [self.fitness(p) for p in particles]
        scatter = ax2.scatter(particles, [self.fitness(p) for p in particles], 
                             c=particle_colors, cmap='viridis', s=50, alpha=0.7)
        ax2.axhline(y=0, color='r', linestyle='-', label='Hedef (0)')
        ax2.axvline(x=-3, color='g', linestyle='--', alpha=0.5, label='Gerçek çözümler')
        ax2.axvline(x=1, color='g', linestyle='--', alpha=0.5)
        ax2.plot(solution, self.fitness(solution), 'ro', markersize=10, label='Bulunan çözüm')
        ax2.set_xlabel('x değeri')
        ax2.set_ylabel('|f(x)| (Uygunluk)')
        ax2.set_title('Parçacık Dağılımı')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        plt.colorbar(scatter, ax=ax2, label='Uygunluk Değeri')
        
        iterations = [data['iteration'] for data in self.animation_data]
        gbest_values = [data['gbest'] for data in self.animation_data]
        best_fitness = [self.fitness(gbest) for gbest in gbest_values]
        
        ax3.plot(iterations, gbest_values, 'b-o', linewidth=2, markersize=4, label='gbest değeri')
        ax3.axhline(y=-3, color='g', linestyle='--', alpha=0.7, label='Gerçek çözümler')
        ax3.axhline(y=1, color='g', linestyle='--', alpha=0.7)
        ax3.set_xlabel('İterasyon')
        ax3.set_ylabel('gbest x değeri')
        ax3.set_title('gbest Yakınsaması')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        ax4.semilogy(iterations, best_fitness, 'r-o', linewidth=2, markersize=4)
        ax4.axhline(y=1e-6, color='g', linestyle='--', label='Hedef uygunluk (1e-6)')
        ax4.set_xlabel('İterasyon')
        ax4.set_ylabel('En İyi Uygunluk (log)')
        ax4.set_title('Uygunluk Yakınsaması')
        ax4.legend()
        ax4.grid(True, alpha=0.3)
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def show_animation(self):
        if not self.animation_data:
            messagebox.showwarning("Uyarı", "Önce PSO'yu çalıştırın!")
            return
        
        anim_window = tk.Toplevel(self.root)
        anim_window.title("PSO Animasyonu")
        anim_window.geometry("800x600")
        
        fig_anim = Figure(figsize=(8, 6))
        canvas_anim = FigureCanvasTkAgg(fig_anim, anim_window)
        canvas_anim.get_tk_widget().pack(fill="both", expand=True)
        
        def animate(frame):
            fig_anim.clear()
            ax = fig_anim.add_subplot(111)
            
            data = self.animation_data[frame]
            iteration = data['iteration']
            particles = data['particles']
            gbest = data['gbest']
            
            x = np.linspace(-5, 5, 400)
            y = self.equation(x)
            ax.plot(x, y, 'b-', linewidth=2, label='x² + 2x - 3')
            ax.axhline(y=0, color='k', linestyle='--', alpha=0.3)
            
            ax.plot([-3, 1], [0, 0], 'go', markersize=8, label='Gerçek çözümler')
            
            for particle in particles:
                ax.plot(particle, self.equation(particle), 'ro', markersize=6, alpha=0.7)
            
            ax.plot(gbest, self.equation(gbest), 'r*', markersize=15, label=f'gbest: {gbest:.3f}')
            
            ax.set_xlim(-5, 5)
            ax.set_ylim(-10, 30)
            ax.set_xlabel('x')
            ax.set_ylabel('f(x)')
            ax.set_title(f'PSO Animasyonu - İterasyon {iteration}')
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            canvas_anim.draw()
        
        control_frame = tk.Frame(anim_window)
        control_frame.pack(fill="x")
        
        tk.Label(control_frame, text="İterasyon:").pack(side="left")
        slider = tk.Scale(control_frame, from_=0, to=len(self.animation_data)-1, 
                         orient="horizontal", command=lambda x: animate(int(x)))
        slider.pack(side="left", fill="x", expand=True)
        
        animate(0)
    
    def clear_results(self):
        self.results_text.delete(1.0, tk.END)
        self.final_result.config(text="")
        self.animation_data = []
        self.fig.clear()
        self.canvas.draw()
    
    def load_example(self):
        """Örnek verileri yükle"""
        self.particle_count.delete(0, tk.END)
        self.particle_count.insert(0, "3")
        self.max_iter.delete(0, tk.END)
        self.max_iter.insert(0, "50")
        self.c1.delete(0, tk.END)
        self.c1.insert(0, "2.0")
        self.c2.delete(0, tk.END)
        self.c2.insert(0, "2.0")
        self.w.delete(0, tk.END)
        self.w.insert(0, "0.5")
        self.manual_particles.delete(0, tk.END)
        self.manual_particles.insert(0, "3,7,5")
        
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, "Örnek veriler yüklendi!\n")
        self.results_text.insert(tk.END, "Örnek: Başlangıç parçacıkları = [3, 7, 5]\n")
        self.results_text.insert(tk.END, "Denklem: x² + 2x - 3 = 0\n")
        self.results_text.insert(tk.END, "Gerçek çözümler: x = -3 ve x = 1\n")
        self.results_text.insert(tk.END, "PSO Çalıştır butonuna tıklayın...")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = PSO_EquationSolver()
    app.run()