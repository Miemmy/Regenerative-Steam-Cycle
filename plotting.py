import matplotlib.pyplot as plt
import numpy as np
import CoolProp.CoolProp as CP

def plot_dual_diagrams(results):
    # Create a figure with 2 subplots (1 row, 2 columns)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # ==========================
    # PLOT 1: T-s Diagram
    # ==========================
    # 1. Saturation Dome
    T_dome = np.linspace(273.16, 647.096 - 0.1, 300)
    s_l = [CP.PropsSI('S', 'T', T, 'Q', 0, 'Water')/1000 for T in T_dome]
    s_v = [CP.PropsSI('S', 'T', T, 'Q', 1, 'Water')/1000 for T in T_dome]
    
    ax1.plot(s_l, T_dome, 'k-', alpha=0.3)
    ax1.plot(s_v, T_dome, 'k-', alpha=0.3)
    
    # 2. Cycle Points
    pts = results['Points']
    s_exp = pts['4'][0] / 1000 # kJ
    T_list = [pts['4'][1], pts['5'][1], pts['6'][1], pts['7'][1], pts['8'][1]]
    
    # 3. Plot Expansion
    ax1.plot([s_exp]*5, T_list, 'r-o', linewidth=2, markersize=5, label='Expansion')
    ax1.set_xlabel("Entropy (kJ/kg K)")
    ax1.set_ylabel("Temperature (K)")
    ax1.set_title("T-s Diagram")
    ax1.grid(True, alpha=0.3)

    # ==========================
    # PLOT 2: P-v Diagram
    # ==========================
    # 1. Saturation Dome (P vs log(v))
    # We plot P on log scale usually, or v on log scale. 
    # Let's use linear P but log scale for V usually looks better, 
    # but for this specific assignment, linear-linear is often clearer.
    
    P_dome = np.linspace(0.04e5, 220e5, 100) # From cond P to Critical P
    v_l = []
    v_v = []
    
    for P in P_dome:
        v_l.append(1.0 / CP.PropsSI('D', 'P', P, 'Q', 0, 'Water'))
        v_v.append(1.0 / CP.PropsSI('D', 'P', P, 'Q', 1, 'Water'))
        
    ax2.plot(v_l, [p/1e5 for p in P_dome], 'k-', alpha=0.3)
    ax2.plot(v_v, [p/1e5 for p in P_dome], 'k-', alpha=0.3)
    
    # 2. Extract P and v points
    v_list = [pts['4'][3], pts['5'][3], pts['6'][3], pts['7'][3], pts['8'][3]]
    P_list_bar = [pts['4'][2]/1e5, pts['5'][2]/1e5, pts['6'][2]/1e5, pts['7'][2]/1e5, pts['8'][2]/1e5]
    
    # 3. Plot Expansion
    ax2.plot(v_list, P_list_bar, 'b-o', linewidth=2, markersize=5, label='Expansion')
    
    # Annotate points
    for i, (v, p) in enumerate(zip(v_list, P_list_bar)):
        label = "4" if i==0 else f"Bleed {i}" if i<4 else "Cond"
        ax2.text(v, p, f" {label}", fontsize=8)

    ax2.set_xlabel("Specific Volume (m³/kg)")
    ax2.set_ylabel("Pressure (bar)")
    ax2.set_title("P-v Diagram")
    ax2.set_xscale('log') # Log scale for V helps visualize the massive expansion
    ax2.set_yscale('log') # Log scale for P helps see the condenser pressure
    ax2.grid(True, alpha=0.3, which="both")

    plt.tight_layout()
    return fig