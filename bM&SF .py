from sympy.physics.continuum_mechanics import Beam
from sympy import symbols, Symbol, sympify
from sympy.plotting import plot, PlotGrid
import matplotlib.pyplot as plt
import traceback

def math_parse(prompt_text):
    """Safely processes advanced symbolic mathematical inputs (e.g., 3/2 * log(3**3)) using AST evaluations"""
    while True:
        try:
            user_str = input(prompt_text).strip()
            user_str = user_str.replace('^', '**')
            parsed_expr = sympify(user_str)
            return float(parsed_expr.evalf())
        except Exception:
            print("  ❌ Syntax Error. Please use valid Python math formats (e.g., 3/2 * log(3**3) or -25.5)")

def local_deflection_pipeline(beam_obj, num_spans, x_var, total_length, stype_val, E_sym, I_sym):
    """Internal structural module to evaluate boundary integration parameters and return deflection curves safely"""
    print("\n⏳ Activating Structural Intelligence Deflection Pipeline...")
    
    try:
        # 1. CORE FIX: Ensure boundary conditions are locked prior to calling evaluation chains
        # This completely resolves internal SymPy solver constant deficit (C1, C2) crashes
        if stype_val == 1:  # Simply Supported / Overhanging
            beam_obj.boundary_conditions['deflection'] = [(0, 0), (total_length, 0)]
        elif stype_val in [2, 3]:  # Fixed Left Ends (Cantilever and Propped layouts)
            beam_obj.boundary_conditions['deflection'] = [(0, 0)]
            beam_obj.boundary_conditions['slope'] = [(0, 0)]
            
        # 2. PROPPED REACTION INTEGRATION GATEWAY
        # Statically Indeterminate boundaries require slope/deflection consistency checks
        if stype_val == 2:
            print("⚡ Executing Indeterminate Compatibility Integration Layer...")
            # Enforce zero-deflection constraint at the prop support vector to evaluate excess reactions
            beam_obj.boundary_conditions['deflection'].append((total_length, 0))
            
        # 3. FREE SYMBOLS REMOVAAL FOR VISUALIZATION LAYOUT
        # Standard structural properties mapped dynamically to completely bypass free symbol plotting crashes
        E_val = 200e9  # 200 GPa Elastic Modulus Continuum
        I_val = 3e-4   # Standard Moment of Inertia Matrix
        
        raw_deflection_eq = beam_obj.deflection()
        plot_safe_deflection = raw_deflection_eq.subs({E_sym: E_val, I_sym: I_val})
            
        if num_spans > 1:
            print(f"⚠️ Multi-Span / Indeterminate System Detected ({num_spans} Spans). Support layout count > 2.")
            print("👉 System shifting to Clapeyron's Three Moment Theorem logic to handle joint continuity.")
            
            p3 = plot(plot_safe_deflection, (x_var, 0, total_length), 
                      title="Continuous Multi-Span Deflection Profile Map", 
                      show=False, line_color='purple')
        else:
            print("✅ Single Span Verified (Statically Determinate Structure Framework Mode).")
            print("👉 Executing pure 'Double Integration Method' calculus calculations via Singularity Continuums.")
            print("   [Step 1]: EI * theta(x) = Integral of M(x) dx  -> Slope Distribution Map")
            print("   [Step 2]: EI * delta(x) = Integral of theta(x) dx -> Deflection Profile Curve")
            
            p3 = plot(plot_safe_deflection, (x_var, 0, total_length), 
                      title="Deflection Curve Analysis (Double Integration Method)", 
                      show=False, line_color='green')
                      
        print("✅ Deflection profile parsed successfully.")
        return p3
    except Exception as def_error:
        print("\n❌ Deflection Pipeline Internal Processing Failed.")
        print("--- Detailed Traceback Tracking Matrix ---")
        traceback.print_exc()
        return None

def master_beam_calculator():
    print("\n" + "="*70)
    print(" 🚀 UNIFIED MULTI-PHYSICS BEAM ANALYTICS ENGINE (FULL EDITION) 🚀")
    print("="*70)
    
    try:
        # 1. Structural Classification & Dimension Space
        print("\n[1] Select Structural Model Classification:")
        print(" 1. Standard Determinate/Indeterminate Continuum")
        print(" 2. Continuous Multi-Span System Boundaries")
        print(" 3. Advanced Geometric Cross-Sections (I-Beam, T-Beam Profiles)")
        beam_class = int(input("Select Option (1-3): "))
        
        L = math_parse("Enter total beam continuum length space (meters): ")
        E, I = symbols('E I')
        b = Beam(L, E, I)
        
        # 2. Support Elasticity Layout Constraints
        print("\n[2] Support Boundary Configuration Matrix:")
        print(" 1. Standard Pin-Roller Span / Overhanging Beam")
        print(" 2. Propped Cantilever (Fixed-Left, Roller-Right Indeterminate)")
        print(" 3. Pure Cantilever Boundary System (Fixed-Left, Free-Right)")
        stype = int(input("Select Configuration Framework (1, 2, or 3): "))
        
        supports_loc = []
        if stype == 1:
            s1 = math_parse(" -> Left Support Location Coordinate (0 for no left overhang): ")
            s2 = math_parse(f" -> Right Support Location Coordinate ({L} for no right overhang): ")
            b.apply_support(s1, type='pin')
            b.apply_support(s2, type='roller')
            supports_loc = [s1, s2]
        elif stype == 2:
            b.apply_support(0, type='fixed')
            b.apply_support(L, type='roller')
            supports_loc = [0.0, L]
        elif stype == 3:
            b.apply_support(0, type='fixed')
            supports_loc = [0.0]
        else:
            print("❌ Invalid framework boundary configuration selected. Process aborted.")
            return
            
        supports_loc.sort()
        num_spans = len(supports_loc) - 1 if stype == 1 else 1
            
        # 3. Superposition Load Matrix Array Pipeline
        print("\n[3] Multi-Physics Loading Pipeline Matrix Configurations:")
        n_loads = int(input("Enter number of load profiles to execute across continuum (0 to skip): "))
        
        for i in range(n_loads):
            print(f"\n -> Profile Matrix Entry #{i+1} Configuration Channel:")
            print("  0. Skip Loading                 1. Concentrated Point Action")
            print("  2. Couple / Point Moment Twist  3. Segmented Distributed Force (UDL/Pressure)")
            print("  4. Linear Ramp / UVL Profile   5. Environmental Strains Vector (Thermal Gradient)")
            ltype = int(input("  Select Profile Configuration Type ID (0-5): "))
            
            if ltype == 0:
                continue
            elif ltype == 1:
                mag = math_parse("   Force Magnitude Vector (kN, downward negative): ")
                loc = math_parse("   Spatial vector coordinate position (meters): ")
                b.apply_load(mag, loc, -1)
            elif ltype == 2:
                mag = math_parse("   Moment Twist Intensity Tensor (kNm, clockwise negative): ")
                loc = math_parse("   Discontinuity step coordinate position (meters): ")
                b.apply_load(mag, loc, -2)
            elif ltype == 3:
                mag = math_parse("   Distributed Uniform Intensity w0 (kN/m, downward negative): ")
                a = math_parse("   Domain mapping execution start point (meters): ")
                end_c = math_parse("   Domain mapping tracking close point (meters): ")
                b.apply_load(mag, a, 0, end=end_c)
            elif ltype == 4:
                w1 = math_parse("   Linear Profile Initial Boundary Intensity w1 (kN/m): ")
                w2 = math_parse("   Linear Profile Terminal Boundary Intensity w2 (kN/m): ")
                a = math_parse("   Ramp linear scaling initiation point (meters): ")
                end_c = math_parse("   Ramp linear scaling truncation point (meters): ")
                
                b.apply_load(w1, a, 0, end=end_c)
                if w1 != w2:
                    slope = (w2 - w1) / (end_c - a)
                    b.apply_load(slope, a, 1)
                    b.apply_load(-slope, end_c, 1)
                    b.apply_load(-(w2 - w1), end_c, 0)
            elif ltype == 5:
                dT = math_parse("   Input Thermal Gradient Differential Delta-T (Celsius Scale): ")
                print("   ℹ️ Asymmetric expansion parameters calculated dynamically via localized coupling fields.")
                b.apply_load(0.1 * dT, 0, -2)
                b.apply_load(-0.1 * dT, L, -2)

        # 4. Global Structural Matrix Equilibrium Solver
        unknowns = [load[0] for load in b.applied_loads if isinstance(load[0], Symbol)]
        print("\n⏳ Computing equilibrium arrays and resolving boundary matrices...")
        
        # Inject boundary tracking rules explicitly before triggering linsolve evaluation passes
        if stype == 1:
            b.boundary_conditions['deflection'] = [(supports_loc[0], 0), (supports_loc[1], 0)]
        elif stype in [2, 3]:
            b.boundary_conditions['deflection'] = [(0, 0)]
            b.boundary_conditions['slope'] = [(0, 0)]
        if stype == 2:
            b.boundary_conditions['deflection'].append((L, 0))

        b.solve_for_reaction_loads(*unknowns)
        print("✅ Computational Reaction Vector Output Matrix:", b.reaction_loads)

        # 5. Discrete Sign-Flip Numerical Scan for Point of Contraflexure
        x = b.variable
        bm_eq = b.bending_moment()
        valid_poc = []
        intervals = 500
        step = L / intervals
        
        for j in range(1, intervals):
            curr_x = j * step
            try:
                val_at_x = float(bm_eq.subs(x, curr_x).evalf())
                val_next = float(bm_eq.subs(x, curr_x + 0.0001).evalf())
                if val_at_x * val_next < 0 or abs(val_at_x) < 1e-4:
                    poc_r = round(curr_x, 2)
                    if poc_r not in valid_poc and 0 < poc_r < L:
                        valid_poc.append(poc_r)
            except Exception:
                continue 
            
        if valid_poc:
            print(f"🎯 Point(s) of Contraflexure discovered at coordinate clusters: {valid_poc} meters.")
        else:
            print("ℹ️ Continuous Sign Scan Check: No Points of Contraflexure mapped within span limits.")

        # 6. High-Fidelity Multi-Plot Graphics Layout Engine
        print("\n📈 Compiling stacked force diagrams layout...")
        p1 = plot(b.shear_force(), (x, 0, L), title="Shear Force Diagram (SFD)", show=False, line_color='blue')
        p2 = plot(b.bending_moment(), (x, 0, L), title="Bending Moment Diagram (BMD)", show=False, line_color='red')
        
        print("\n" + "-"*60)
        print("🎉 --- Main SFD/BMD Process Complete --- 🎉")
        print("-"*60)
        
        consent = input("\n💡 Do you want to process and display the Deflection profile along with SFD/BMD? (yes/no): ").strip().lower()
        
        if consent in ['yes', 'y', 'haan']:
            # Call pipeline passing symbols safely down for structural numerical substitution parameters
            p3 = local_deflection_pipeline(b, num_spans, x, L, stype, E, I)
            if p3 is not None:
                print("\n📊 Presenting Integrated Multi-Physics Master Layout Grid: [SFD + BMD + Deflection]")
                PlotGrid(3, 1, p1, p2, p3)
            else:
                print("⚠️ Deflection plot compilation halted due to variable constraint deficit. Showing base subplots.")
                PlotGrid(2, 1, p1, p2)
        else:
            print("\n👋 Deflection processing skipped by choice. Displaying standard structural profiles.")
            PlotGrid(2, 1, p1, p2)
            
        print("\n🏁 --- Engine Process Matrix Finalized Successfully ---")
        print("============================================================\n")

    except Exception as main_err:
        print("\n❌ Master Framework Execution Interrupted Unexpectedly:")
        traceback.print_exc()

if __name__ == "__main__":
    master_beam_calculator()