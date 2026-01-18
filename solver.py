import CoolProp.CoolProp as CP

class RegenerativeCycle:
    def __init__(self, P_boiler_bar, T_boiler_C, P_cond_bar, turbine_eff=1.0, pump_eff=1.0):
        self.P_boiler = P_boiler_bar * 1e5
        self.T_boiler = T_boiler_C + 273.15
        self.P_cond = P_cond_bar * 1e5
        self.eta_t = turbine_eff
        self.eta_p = pump_eff

    def solve(self):
        # --- 1. Temp Steps ---
        T_sat_boiler = CP.PropsSI('T', 'P', self.P_boiler, 'Q', 0, 'Water')
        T_sat_cond = CP.PropsSI('T', 'P', self.P_cond, 'Q', 0, 'Water')
        delta_T = (T_sat_boiler - T_sat_cond) / 4.0
        
        # Bleed Temps & Pressures
        T_sat_a = T_sat_boiler - delta_T
        T_sat_b = T_sat_a - delta_T
        T_sat_c = T_sat_b - delta_T
        
        P_a = CP.PropsSI('P', 'T', T_sat_a, 'Q', 1, 'Water')
        P_b = CP.PropsSI('P', 'T', T_sat_b, 'Q', 1, 'Water')
        P_c = CP.PropsSI('P', 'T', T_sat_c, 'Q', 1, 'Water')

        # --- 2. Enthalpies ---
        h4 = CP.PropsSI('H', 'P', self.P_boiler, 'T', self.T_boiler, 'Water')
        s4 = CP.PropsSI('S', 'P', self.P_boiler, 'T', self.T_boiler, 'Water')
        
        def expand(P_target, s_in, h_in, eta):
            h_ideal = CP.PropsSI('H', 'P', P_target, 'S', s_in, 'Water')
            return h_in - eta * (h_in - h_ideal)

        h5 = expand(P_a, s4, h4, self.eta_t)
        h6 = expand(P_b, s4, h4, self.eta_t)
        h7 = expand(P_c, s4, h4, self.eta_t)
        h8 = expand(self.P_cond, s4, h4, self.eta_t)

        # Drains & Feedwater
        v_cond = 0.00101 
        w_pump = v_cond * (self.P_boiler - self.P_cond) / self.eta_p
        
        h14 = CP.PropsSI('H', 'P', P_a, 'Q', 0, 'Water')
        h16 = CP.PropsSI('H', 'P', P_b, 'Q', 0, 'Water')
        h18 = CP.PropsSI('H', 'P', P_c, 'Q', 0, 'Water')
        
        h1 = CP.PropsSI('H', 'P', self.P_boiler, 'T', T_sat_a, 'Water')
        h12 = CP.PropsSI('H', 'P', self.P_boiler, 'T', T_sat_b, 'Water')
        h11 = CP.PropsSI('H', 'P', self.P_boiler, 'T', T_sat_c, 'Water')
        h10 = CP.PropsSI('H', 'P', self.P_cond, 'Q', 0, 'Water') + w_pump
        
        h15, h17 = h14, h16 # Throttling

        # --- 3. Mass Balance ---
        ya = (h1 - h12) / (h5 - h14)
        yb = ((h12 - h11) - ya * (h15 - h16)) / (h6 - h16)
        yc = ((h11 - h10) - (ya + yb) * (h17 - h18)) / (h7 - h18)

        # --- 4. Efficiency ---
        w_turb = (1.0*(h4-h5)) + ((1-ya)*(h5-h6)) + ((1-ya-yb)*(h6-h7)) + ((1-ya-yb-yc)*(h7-h8))
        w_net = w_turb - w_pump
        q_in = h4 - h1
        
        # --- UNIT CONVERSION FIX ---
        w_net_kj = w_net / 1000.0  
        eta_cycle = w_net / q_in
        ssc = 3600.0 / w_net_kj 

        # --- 5. CALCULATE SPECIFIC VOLUMES FOR P-v PLOT ---
        # v = 1 / Density
        v4 = 1.0 / CP.PropsSI('D', 'P', self.P_boiler, 'T', self.T_boiler, 'Water')
        
        # For expansion points (approximate v using P and s)
        v5 = 1.0 / CP.PropsSI('D', 'P', P_a, 'S', s4, 'Water')
        v6 = 1.0 / CP.PropsSI('D', 'P', P_b, 'S', s4, 'Water')
        v7 = 1.0 / CP.PropsSI('D', 'P', P_c, 'S', s4, 'Water')
        v8 = 1.0 / CP.PropsSI('D', 'P', self.P_cond, 'S', s4, 'Water')

        # --- FINAL RETURN ---
        return {
            "Efficiency": eta_cycle,
            "SSC": ssc,
            "Bleed_P_bar": [P_a/1e5, P_b/1e5, P_c/1e5],
            "Mass_Fractions": [ya, yb, yc],
            "Points": {
                # Format: [Entropy, Temperature, Pressure, Volume]
                "4": [s4, self.T_boiler, self.P_boiler, v4],
                "5": [s4, T_sat_a, P_a, v5],
                "6": [s4, T_sat_b, P_b, v6],
                "7": [s4, T_sat_c, P_c, v7],
                "8": [s4, T_sat_cond, self.P_cond, v8]
            }
        }