import matplotlib.pyplot as plt
import numpy as np
import CoolProp.CoolProp as CP

def plot_ts_diagram(results):
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # 1. Background Dome
    T_dome = np.linspace(273.16, 647.096 - 0.1, 300) 
    s_dome_l = [CP.PropsSI('S', 'T', T, 'Q', 0, 'Water')/1000 for T in T_dome]
    s_dome_v = [CP.PropsSI('S', 'T', T, 'Q', 1, 'Water')/1000 for T in T_dome]
    
    ax.plot(s_dome_l, T_dome, 'k-', alpha=0.3)
    ax.plot(s_dome_v, T_dome, 'k-', alpha=0.3)
    
    # 2. Extract Points from JSON
    pts = results['Points']
    s_exp = pts['4'][0] / 1000  # Convert to kJ
    T_high = pts['4'][1]
    T_low = pts['8'][1]
    
    # 3. Plot Cycle
    ax.plot([s_exp, s_exp], [T_high, T_low], 'r-', linewidth=2, label='Ideal Expansion')
    ax.plot(s_exp, T_high, 'ro')
    
    for i, T in enumerate([pts['5'][1], pts['6'][1], pts['7'][1]]):
        ax.plot(s_exp, T, 'bo')
        ax.text(s_exp + 0.1, T, f"Bleed {i+1}", fontsize=8)

    ax.set_xlabel("Entropy (kJ/kg K)")
    ax.set_ylabel("Temperature (K)")
    ax.grid(True, alpha=0.3)
    return fig