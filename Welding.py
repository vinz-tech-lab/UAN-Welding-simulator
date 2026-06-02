import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Set page config
st.set_page_config(page_title="Comprehensive Welding Simulator", layout="wide")

# Initialize Session State variables for student tracking
if 'student_name' not in st.session_state:
    st.session_state.student_name = ""

# Sidebar Navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", [
    "0. Introduction & Setup",
    "1. Comprehensive Theory", 
    "2. Basic Process Simulations", 
    "3. Advanced Engineering Labs",
    "4. Application Exercises"
])

# ---------------------------------------------------------
# 0. INTRODUCTION & SETUP
# ---------------------------------------------------------
if page == "0. Introduction & Setup":
    st.title("🎓 Welcome to the Welding Engineering Simulator")
    
    st.markdown("""
    ### About This Application
    This comprehensive interactive learning tool is designed for engineering students and welding professionals. 
    It bridges the gap between metallurgical theory and practical welding execution. By using this simulator, you will:
    
    * **Learn** the foundational physics and chemistry of oxyacetylene and electric arc welding.
    * **Simulate** how changing machine parameters directly affects the physical dimensions of a weld.
    * **Analyze** complex metallurgical variables like Carbon Equivalent (CE) and Cooling Time ($\\Delta t_{8/5}$) to predict phase transformations.
    * **Test** your knowledge through applied engineering scenarios.
    
    ---
    """)
    
    st.subheader("Student Setup")
    st.markdown("Please enter your name below before beginning the modules. Your name will be recorded for the final evaluation in the Application Exercises.")
    
    # Text input for student name
    name_input = st.text_input("Enter your full name:", value=st.session_state.student_name)
    
    if name_input:
        st.session_state.student_name = name_input
        st.success(f"Welcome, **{st.session_state.student_name}**! Your session is active. Please use the sidebar to proceed to **1. Comprehensive Theory**.")

# ---------------------------------------------------------
# 1. COMPREHENSIVE THEORY SECTION
# ---------------------------------------------------------
elif page == "1. Comprehensive Theory":
    st.title("Welding Theory & Principles")
    st.markdown("Review the foundational concepts, formulas, and metallurgy required to operate the simulators and solve the exercises.")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Process Basics", 
        "Heat Input & Dimensions", 
        "Metallurgy & Weldability", 
        "Electrodes & Selection", 
        "Heat Transfer Factors",
        "HAZ & Phase Transformations"
    ])
    
    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            st.header("🔥 Oxyacetylene Welding (OAW)")
            st.markdown("""
            Oxyacetylene welding uses the combustion of oxygen and acetylene to melt base metals.
            * **Neutral Flame (1:1 Ratio):** Burns at ~3,200°C. Ideal for general steel welding, preventing both oxidation and carbon absorption.
            * **Oxidizing Flame (Excess Oxygen):** Burns slightly hotter (~3,300°C) but causes the metal to spark, oxidize, and become brittle.
            * **Carburizing Flame (Excess Acetylene):** Cooler flame (~3,000°C) that introduces carbon into the weld pool, useful only for hard-facing or specific high-carbon steels.
            """)
        with col2:
            st.header("⚡ Electric Arc Welding")
            st.markdown("""
            Electric Arc welding uses an electrical power supply to create an arc (up to 6,500°C) between an electrode and the base material.
            * **Current (Amps):** The primary driver of heat and penetration depth. High current causes deep penetration but risks burn-through.
            * **Voltage (Volts):** Controls the arc length and affects the width of the weld bead.
            * **Travel Speed:** How fast the torch moves. Slower speeds increase heat input per millimeter, while faster speeds reduce it.
            """)
            
    with tab2:
        st.header("🌡️ Heat Input Calculation")
        st.markdown("""
        Heat input dictates the volume of the melted base metal and the size of the Heat Affected Zone (HAZ). 
        
        **Formula:**
        $Q = \\frac{V \\times I \\times 60 \\times \\eta}{S \\times 1000}$
        
        *Where:*
        * **Q** = Heat Input (kJ/mm)
        * **V** = Voltage (Volts)
        * **I** = Current (Amps)
        * **S** = Travel Speed (mm/min)
        * **$\\eta$** = Arc efficiency (e.g., 0.8 for SMAW/Stick welding)
        """)
        
    with tab3:
        col1, col2 = st.columns(2)
        with col1:
            st.header("🔬 Carbon Equivalent (CE)")
            st.markdown("""
            The Carbon Equivalent formula predicts the hardenability and cold-cracking susceptibility of steel based on its alloy composition.
            
            **IIW Formula:**
            $CE = \\%C + \\frac{\\%Mn}{6} + \\frac{\\%Cr + \\%Mo + \\%V}{5} + \\frac{\\%Ni + \\%Cu}{15}$
            
            * **CE < 0.35:** Excellent weldability, no preheat needed.
            * **CE 0.35 - 0.55:** Fair weldability, preheat recommended to slow cooling.
            * **CE > 0.55:** Poor weldability, strict preheating and low-hydrogen practices mandatory to prevent cracking.
            """)
        with col2:
            st.header("⏱️ Cooling Time ($\\Delta t_{8/5}$)")
            st.markdown("""
            The cooling time from 800°C to 500°C ($\\Delta t_{8/5}$) determines the final microstructure of the steel in the HAZ.
            
            * **Fast Cooling (Short $\\Delta t_{8/5}$):** Promotes hard, brittle **Martensite**.
            * **Slow Cooling (Long $\\Delta t_{8/5}$):** Promotes softer, ductile **Ferrite/Pearlite**.
            
            Preheating the metal (increasing $T_0$) or increasing the heat input ($Q$) will lengthen the cooling time, helping to avoid brittle martensitic structures.
            """)
            
    with tab4:
        st.header("🛠️ Electrode Nomenclature & Selection")
        st.markdown("""
        Electrodes bridge the electrical gap to create the arc and often provide the filler metal to build the joint.
        
        ### AWS Nomenclature Example: **E7018**
        * **E**: Stands for Electrode.
        * **70**: Tensile strength in thousands of psi (70,000 psi).
        * **1**: Welding position (1 = All positions, 2 = Flat/Horizontal only).
        * **8**: Coating type and current compatibility (8 = Low-hydrogen potassium coating, AC or DC+).
        
        ### Major Electrode Categories
        """)
        st.table({
            "Category": ["Consumable (SMAW)", "Consumable (GMAW)", "Non-Consumable (GTAW)"],
            "Description": ["Flux-coated rods that melt to provide filler and shielding gas.", "Continuous bare wire fed through a gun.", "Tungsten rods that do not melt; filler metal is added separately."],
            "Examples": ["E6010, E7018", "ER70S-6", "EWTh-2 (Thoriated Tungsten)"]
        })
        st.markdown("""
        ### Core Selection Rules
        * **Match Base Metal:** The electrode's ultimate tensile strength should match or slightly exceed the base metal.
        * **Position Constraints:** Ensure the electrode is rated for your required position (flat, vertical, overhead).
        * **Current Type:** Verify the flux coating is compatible with your machine's polarity (AC, DCEP, DCEN).
        * **Service Conditions:** Use low-hydrogen electrodes (like EXX18) for high-stress, thick sections to prevent hydrogen-induced cracking.
        """)

    with tab5:
        st.header("🌊 Heat Transfer Factors")
        st.markdown("""
        Understanding how heat travels from the machine, into the arc, and through the metal is critical for predicting weld dimensions and metallurgical changes.
        
        ### Arc Efficiency ($\\eta$)
        Not all electrical energy generated reaches the workpiece. Heat is lost to the environment, the torch, and shielding gases. The actual energy transferred is the net heat input.
        
        **Formula:** $Q_{net} = \\eta \\times Q_{gross}$
        
        * **SMAW (Stick):** $\\eta \\approx 0.75 - 0.85$
        * **GMAW (MIG):** $\\eta \\approx 0.80 - 0.90$ (Highly efficient, localized arc).
        * **GTAW (TIG):** $\\eta \\approx 0.60 - 0.80$ (Considerable heat is lost to the water-cooled torch and non-consumable tungsten).
        
        ### Modes of Heat Transfer in Welding
        * **Conduction:** The dominant factor *inside* the base metal. Heat rapidly flows away from the weld pool into the colder base material, dictating the cooling rate and the size of the Heat Affected Zone (HAZ).
        * **Convection:** Heat lost to the shielding gases and surrounding atmospheric air.
        * **Radiation:** Intense electromagnetic radiation (visible, UV, infrared) lost from the arc column itself.
        
        ### Dimensional Heat Flow (2D vs. 3D)
        * **Thin Plates (2D Heat Flow):** Heat can only conduct laterally (parallel to the surface). The metal generally cools slower.
        * **Thick Plates (3D Heat Flow):** Heat conducts laterally and downward into the thickness of the plate. This acts as a massive heat sink, drastically increasing the cooling rate and the risk of forming brittle martensite.
        """)

    with tab6:
        st.header("🔍 Heat-Affected Zone (HAZ) Theory")
        st.markdown("""
        The **Heat-Affected Zone (HAZ)** is the area of base material that has not been melted but has had its microstructure and mechanical properties altered by the intense heat of welding. 
        Because it undergoes rapid heating and cooling without melting, it is often the weakest point in a welded joint and the most susceptible to cracking.
        
        ### 🔬 Phase Transformations in Steel
        During welding, the steel in the HAZ experiences severe thermal cycling:
        1. **Heating Phase:** As temperatures exceed the critical transformation points ($A_1$ and $A_3$ lines, typically above 723°C), the original Ferrite/Pearlite structure transforms into **Austenite**. 
        2. **Grain Growth:** Near the fusion boundary, temperatures are extremely high (up to 1400°C), causing Austenite grains to grow very large. Large grains reduce toughness.
        3. **Cooling Phase:** How the Austenite cools dictates the final structure:
            * **Slow Cooling:** Austenite transforms back into ductile, tough **Ferrite and Pearlite**.
            * **Moderate Cooling:** Forms **Bainite**, which is harder but retains some toughness.
            * **Rapid Cooling:** Carbon gets trapped in the lattice, forming **Martensite**—an extremely hard, brittle structure highly prone to hydrogen-induced cold cracking.
            
        ### ✅ Optimal Choices & Best Practices
        To mitigate HAZ weaknesses and prevent failure, welding engineers must make optimal process choices:
        
        * **1. Apply Preheating:** By heating the base metal before welding, the temperature gradient is reduced. This fundamentally slows down the cooling rate (lengthening $\\Delta t_{8/5}$) and prevents the formation of brittle Martensite.
        * **2. Control Heat Input ($Q$):**
            * *Too High:* Causes excessive grain growth in the HAZ, severely reducing impact toughness.
            * *Too Low:* Leads to incredibly fast cooling rates and Martensite formation. 
            * *Optimal:* A balanced heat input ensures a moderate cooling rate and a narrow, tough HAZ.
        * **3. Post-Weld Heat Treatment (PWHT):** If Martensite does form, heating the completed weld to around 600°C (tempering) will relieve internal residual stresses and soften the brittle Martensite, restoring ductility.
        * **4. Use Low-Hydrogen Consumables:** Brittle HAZ structures are highly susceptible to Hydrogen-Induced Cracking (HIC). Using low-hydrogen electrodes (e.g., E7018) prevents moisture/hydrogen from entering the weld pool and diffusing into the HAZ.
        """)

# ---------------------------------------------------------
# 2. BASIC PROCESS SIMULATIONS
# ---------------------------------------------------------
elif page == "2. Basic Process Simulations":
    st.title("Basic Process Simulations")
    st.markdown("Adjust standard machine parameters to see their immediate physical effects.")
    
    sim_type = st.radio("Select Process:", ["Electric Arc", "Oxyacetylene"], horizontal=True)
    st.markdown("---")
    
    if sim_type == "Electric Arc":
        col_params, col_plot = st.columns([1, 2])
        with col_params:
            st.subheader("Welding Parameters")
            current = st.slider("Current (Amps)", 50, 300, 120, 10)
            voltage = st.slider("Voltage (Volts)", 15, 40, 22, 1)
            speed = st.slider("Travel Speed (mm/min)", 50, 500, 250, 10)
            efficiency = 0.8 
            
            heat_input = (voltage * current * 60 * efficiency) / (speed * 1000)
            st.info(f"**Calculated Heat Input:** {heat_input:.2f} kJ/mm")
            
            st.subheader("Result Explanation:")
            if heat_input < 0.5:
                st.warning("""
                **Insufficient Heat Input (< 0.5 kJ/mm)**
                
                The electrical energy provided is too low to properly melt the base metal. The resulting weld pool is shallow and narrow. 
                * **Physical Result:** This typically causes a **lack of penetration** (failure to reach the root of the joint) or **lack of fusion** (the filler metal sits on top of the base metal without bonding). 
                * **Consequence:** The joint will be structurally weak and prone to snapping under load.
                """)
            elif heat_input > 2.5:
                st.error("""
                **Excessive Heat Input (> 2.5 kJ/mm)**
                
                The electrical energy is far too high. You are melting significantly more base metal than necessary, creating a massive, deep liquid pool.
                * **Physical Result:** This leads directly to **burn-through** (where the arc melts a hole completely through the plate).
                * **Consequence:** The immense heat causes severe thermal distortion (warping) of the plate and creates an oversized, weakened Heat-Affected Zone (HAZ) with large, brittle grains.
                """)
            else:
                st.success("""
                **Optimal Heat Input (0.5 - 2.5 kJ/mm)**
                
                The heat energy perfectly balances the melting of the filler and base metals. 
                * **Physical Result:** The arc digs to an appropriate depth, achieving good root penetration, while spreading wide enough to tie into the toes of the joint smoothly. 
                * **Consequence:** A strong, stable joint with minimal thermal distortion and a healthy metallurgical profile.
                """)

        with col_plot:
            st.subheader("Weld Pool Profile")
            x = np.linspace(-10, 10, 400)
            width = np.clip(heat_input * 4, 2, 15)
            depth = np.clip(heat_input * 3, 1, 10)
            
            y_surface = np.zeros_like(x)
            y_weld = -depth * np.exp(-(x**2) / (width**2 / 4))
            
            fig, ax = plt.subplots(figsize=(8, 4))
            ax.plot(x, y_surface, color="black", linestyle="--", label="Surface")
            ax.fill_between(x, y_weld, y_surface, color="orange", alpha=0.7, label="Weld Pool")
            ax.fill_between(x, -12, y_weld, color="gray", alpha=0.3, label="Base Metal")
            
            ax.set_ylim(-12, 3)
            ax.set_title(f"Cross-Section (Width: ~{width:.1f}mm, Depth: ~{depth:.1f}mm)")
            ax.set_xlabel("Width (mm)")
            ax.set_ylabel("Depth (mm)")
            ax.legend()
            st.pyplot(fig)

    elif sim_type == "Oxyacetylene":
        col_params, col_plot = st.columns([1, 2])
        with col_params:
            st.subheader("Gas Mixture")
            oxygen = st.slider("Oxygen Pressure (psi)", 1, 10, 5, 1)
            acetylene = st.slider("Acetylene Pressure (psi)", 1, 10, 5, 1)
            
            ratio = oxygen / acetylene
            
            st.subheader("Flame Characteristics:")
            if 0.95 <= ratio <= 1.05:
                flame_type, temp, color = "Neutral Flame", 3200, "cyan"
                st.success(f"""
                **{flame_type} (Ratio ~1:1)**
                
                This is the perfect stoichiometric balance. The oxygen completely consumes the acetylene. 
                * **Chemical Effect:** Because there is no leftover oxygen to rust the metal, and no leftover carbon to embrittle it, the weld pool remains pure.
                * **Application:** This is the ideal and required setup for welding standard low-carbon steel.
                """)
            elif ratio > 1.05:
                flame_type, temp, color = "Oxidizing Flame", 3300, "purple"
                st.warning(f"""
                **{flame_type} (Excess Oxygen)**
                
                There is too much oxygen in the mix. While this makes the flame burn slightly hotter, the unburned oxygen reacts directly with the molten steel.
                * **Chemical Effect:** The oxygen "rusts" the liquid metal instantly, causing severe sparking, boiling, and porosity (trapped gas bubbles). 
                * **Application:** Never use this for steel. The resulting joint will be porous, brittle, and extremely weak.
                """)
            else:
                flame_type, temp, color = "Carburizing Flame", 3000, "yellow"
                st.error(f"""
                **{flame_type} (Excess Acetylene)**
                
                There is more acetylene than the oxygen can burn. This cooler flame leaves free, unburned carbon in the arc.
                * **Chemical Effect:** The molten weld pool absorbs this free carbon. This artificially spikes the carbon content of the weld, making the metal incredibly hard but disastrously brittle.
                * **Application:** Only used for highly specific applications like hard-facing or brazing, but detrimental to standard structural steel welding.
                """)
            st.write(f"Estimated Peak Core Temp: **{temp}°C**")

        with col_plot:
            st.subheader("Flame Visualization")
            fig, ax = plt.subplots(figsize=(8, 4))
            theta = np.linspace(0, 2*np.pi, 100)
            if flame_type == "Neutral Flame":
                ax.fill(2 * np.cos(theta), 5 * np.sin(theta) + 5, color="cyan", alpha=0.5)
                ax.fill(1 * np.cos(theta), 3 * np.sin(theta) + 3, color="white", alpha=0.9)
            elif flame_type == "Oxidizing Flame":
                ax.fill(1.5 * np.cos(theta), 4 * np.sin(theta) + 4, color="purple", alpha=0.5)
                ax.fill(0.8 * np.cos(theta), 2 * np.sin(theta) + 2, color="white", alpha=0.9)
            else:
                ax.fill(3 * np.cos(theta), 6 * np.sin(theta) + 6, color="yellow", alpha=0.5)
                ax.fill(1.5 * np.cos(theta), 4 * np.sin(theta) + 4, color="orange", alpha=0.7)
                
            ax.set_xlim(-5, 5)
            ax.set_ylim(0, 12)
            ax.axis('off')
            st.pyplot(fig)

# ---------------------------------------------------------
# 3. ADVANCED ENGINEERING LABS
# ---------------------------------------------------------
elif page == "3. Advanced Engineering Labs":
    st.title("Advanced Engineering Labs")
    st.markdown("Analyze metallurgical transformations and weldability metrics.")
    
    lab_type = st.radio("Select Lab:", ["Carbon Equivalent (CE)", "Cooling Time (Δt 8/5)"], horizontal=True)
    st.markdown("---")
    
    if lab_type == "Carbon Equivalent (CE)":
        col1, col2 = st.columns([1, 1])
        with col1:
            st.subheader("Alloy Composition (%)")
            C = st.slider("Carbon (C)", 0.05, 0.80, 0.18, 0.01)
            Mn = st.slider("Manganese (Mn)", 0.10, 2.00, 0.80, 0.05)
            Cr = st.slider("Chromium (Cr)", 0.0, 2.00, 0.0, 0.05)
            Mo = st.slider("Molybdenum (Mo)", 0.0, 1.00, 0.0, 0.05)
            V = st.slider("Vanadium (V)", 0.0, 0.50, 0.0, 0.01)
            Ni = st.slider("Nickel (Ni)", 0.0, 3.00, 0.0, 0.05)
            Cu = st.slider("Copper (Cu)", 0.0, 1.00, 0.0, 0.05)
        
        with col2:
            st.subheader("Metallurgical Analysis")
            ce_value = C + (Mn/6) + ((Cr + Mo + V)/5) + ((Ni + Cu)/15)
            st.metric(label="Calculated Carbon Equivalent (CE)", value=f"{ce_value:.3f}")
            
            if ce_value < 0.35:
                st.success("""
                **Excellent Weldability (Low Hardenability)**
                
                Because the Carbon Equivalent is below 0.35, the steel lacks the necessary alloy density to easily form hard, brittle microstructures during cooling. 
                * **Action:** You can confidently weld this steel at room temperature without any preheating. The risk of Hydrogen-Induced Cold Cracking is virtually zero.
                """)
            elif 0.35 <= ce_value <= 0.55:
                st.warning("""
                **Fair Weldability (Moderate Hardenability)**
                
                With a CE between 0.35 and 0.55, the alloy content is high enough that rapid cooling will trap carbon in the lattice, forming brittle Martensite. 
                * **Action:** **Preheating is recommended (100°C - 200°C).** Raising the ambient temperature of the steel before welding forces the joint to cool down slower, giving carbon time to diffuse safely into ductile Pearlite.
                """)
            else:
                st.error("""
                **Poor Weldability (Extreme Crack Sensitivity)**
                
                A CE over 0.55 means this steel is highly hardenable. Even with standard cooling rates, the HAZ will almost certainly transform into a glassy, brittle layer of Martensite. 
                * **Action:** **Strict thermal controls are mandatory.** You must heavily preheat the metal (200°C - 300°C), maintain high interpass temperatures, use strictly low-hydrogen electrodes (E7018), and perform Post-Weld Heat Treatment (PWHT) to relieve internal stresses.
                """)

    elif lab_type == "Cooling Time (Δt 8/5)":
        col_params, col_plot = st.columns([1, 2])
        with col_params:
            st.subheader("Thermal Variables")
            heat_input = st.slider("Heat Input (Q) [J/mm]", 500, 3000, 1200, 100)
            t0 = st.slider("Preheat Temp (T₀) [°C]", 20, 300, 25, 10)
            thermal_cond = 0.041 
            
            term1 = 1 / (500 - t0)
            term2 = 1 / (800 - t0)
            dt_85 = (heat_input / (2 * np.pi * thermal_cond)) * (term1 - term2)
            
            st.info(f"**Calculated Cooling Time ($\\Delta t_{{8/5}}$):** {dt_85:.1f} seconds")
            
            st.subheader("Phase Transformation Result:")
            if dt_85 < 5:
                phase, color = "Martensite (Brittle)", "red"
                st.error(f"""
                **Predicted Phase:** :{color}[{phase}]
                
                The time spent between 800°C and 500°C is too short (< 5s). The extreme cooling rate locks carbon atoms inside the iron crystal lattice, shearing the grains into jagged, needle-like structures.
                * **Consequence:** The HAZ is now extremely hard, brittle, and highly vulnerable to catastrophic cracking. 
                * **Fix:** Increase the preheat temperature ($T_0$) or increase your heat input ($Q$) to slow down the cooling cycle.
                """)
            elif 5 <= dt_85 <= 15:
                phase, color = "Bainite / Fine Pearlite", "orange"
                st.warning(f"""
                **Predicted Phase:** :{color}[{phase}]
                
                The cooling rate is moderate. Carbon has some time to diffuse, but not entirely.
                * **Consequence:** The resulting structure is Bainite mixed with fine Pearlite. This yields a very good balance of high strength and moderate toughness, suitable for many high-stress structural applications.
                """)
            else:
                phase, color = "Ferrite + Pearlite (Ductile)", "green"
                st.success(f"""
                **Predicted Phase:** :{color}[{phase}]
                
                The cooling time is long and gradual (> 15s). Carbon atoms have ample time to migrate out of the lattice naturally.
                * **Consequence:** The HAZ transforms into soft, ductile Ferrite and Pearlite. This structure is highly resistant to cracking and has excellent impact toughness, though it sacrifices some tensile strength.
                """)

        with col_plot:
            st.subheader("Thermal Cycle (HAZ)")
            t_values = np.linspace(0.1, max(dt_85 * 3, 50), 400)
            T_max = 1500
            k = -np.log((500 - t0) / (800 - t0)) / dt_85 if dt_85 > 0 else 0.1
            temperatures = t0 + (T_max - t0) * np.exp(-k * (t_values))
            
            fig, ax = plt.subplots(figsize=(8, 4))
            ax.plot(t_values, temperatures, color='black', label="Thermal Cycle")
            ax.axhline(800, color='r', linestyle='--', alpha=0.5)
            ax.axhline(500, color='b', linestyle='--', alpha=0.5)
            ax.fill_between(t_values, 500, 800, where=(temperatures >= 500) & (temperatures <= 800), color=color, alpha=0.3, label="Transformation Window")
            ax.set_xlabel("Time (s)")
            ax.set_ylabel("Temperature (°C)")
            ax.set_ylim(0, 1600)
            ax.legend(loc="upper right")
            st.pyplot(fig)

# ---------------------------------------------------------
# 4. APPLICATION EXERCISES
# ---------------------------------------------------------
elif page == "4. Application Exercises":
    st.title("Knowledge Check")
    
    # Check if a name has been entered
    if not st.session_state.student_name:
        st.warning("⚠️ Please go back to the **0. Introduction & Setup** tab and enter your name before taking the test.")
    else:
        st.markdown(f"**Student:** {st.session_state.student_name}")
        st.markdown("Use the theory tab and the simulators to answer the following scenarios.")
        
        st.header("Q1: Arc Welding Defect")
        q1 = st.radio("You are welding and notice severe burn-through and excessive spatter. What is the likely cause?", 
                      ["Travel speed is too fast", "Current is set too high", "Voltage is too low"], index=None)
        if q1 == "Current is set too high":
            st.success("Correct! High current increases heat input excessively, causing burn-through.")
        elif q1:
            st.error("Incorrect. Review the Electric Arc variables in the Theory tab.")
            
        st.markdown("---")
        
        st.header("Q2: Gas Torch Setup")
        q2 = st.radio("To weld a standard low-carbon steel pipe without causing oxidation or carburization, how should you set the gases?", 
                      ["Excess Oxygen", "Excess Acetylene", "Equal parts (1:1 ratio)"], index=None)
        if q2 == "Equal parts (1:1 ratio)":
            st.success("Correct! A neutral flame (1:1) is ideal for standard steels.")
        elif q2:
            st.error("Incorrect. Excess gases lead to metallurgical defects.")

        st.markdown("---")

        st.header("Q3: Preheating Decision")
        q3 = st.radio("You are assigned to weld a 4340 Alloy Steel with a calculated Carbon Equivalent (CE) of 0.72. What is the correct procedure?",
                      ["Weld immediately at room temperature", "Apply strict preheating to slow the cooling rate", "Use an oxidizing flame"], index=None)
        if q3 == "Apply strict preheating to slow the cooling rate":
            st.success("Correct! A CE over 0.55 indicates poor weldability and high risk of martensite/cold cracking. Preheating is mandatory.")
        elif q3:
            st.error("Incorrect. Check the Carbon Equivalent rules in the Theory tab.")

        st.markdown("---")

        st.header("Q4: Microstructure Control")
        q4 = st.radio("If your calculated cooling time ($\\Delta t_{8/5}$) is very short (e.g., 3 seconds), what microstructure will likely form in the HAZ?",
                      ["Ductile Ferrite", "Brittle Martensite", "Neutral Flame"], index=None)
        if q4 == "Brittle Martensite":
            st.success("Correct! Rapid cooling prevents carbon from diffusing, trapping it in a hard, brittle martensitic structure.")
        elif q4:
            st.error("Incorrect. Review the Cooling Time section in the Theory tab.")
            
        st.markdown("---")

        st.header("Q5: Heat Flow and Dimensions")
        q5 = st.radio("You are welding a very thick steel plate. What happens to the heat flow and cooling rate compared to a thin sheet?",
                      ["It becomes 3D heat flow, causing the weld to cool much faster.", "It becomes 2D heat flow, causing the weld to cool much slower.", "Thickness does not affect heat flow."], index=None)
        if q5 == "It becomes 3D heat flow, causing the weld to cool much faster.":
            st.success("Correct! Thick plates act as massive heat sinks pulling heat in three directions, which accelerates the cooling rate and increases the chance of martensite formation.")
        elif q5:
            st.error("Incorrect. Review the Heat Transfer Factors tab in the Theory section.")
            
        st.markdown("---")

        st.header("Q6: Mitigating HAZ Defects")
        q6 = st.radio("To prevent severe grain growth and extreme brittleness in the Heat-Affected Zone (HAZ), which combination is considered an optimal choice?",
                      ["Very high heat input to ensure melting", "Balanced heat input with proper preheating", "No preheating and very low heat input"], index=None)
        if q6 == "Balanced heat input with proper preheating":
            st.success("Correct! Proper preheating slows down the cooling rate to avoid martensite, while balancing heat input prevents the excessive grain growth associated with too much heat.")
        elif q6:
            st.error("Incorrect. Review the HAZ & Phase Transformations tab in the Theory section.")
            
        st.markdown("---")
        
        # Test Evaluation Section
        if st.button("Submit Test & View Results"):
            score = 0
            if q1 == "Current is set too high": score += 1
            if q2 == "Equal parts (1:1 ratio)": score += 1
            if q3 == "Apply strict preheating to slow the cooling rate": score += 1
            if q4 == "Brittle Martensite": score += 1
            if q5 == "It becomes 3D heat flow, causing the weld to cool much faster.": score += 1
            if q6 == "Balanced heat input with proper preheating": score += 1
            
            st.subheader("🎓 Final Evaluation")
            st.info(f"**Student:** {st.session_state.student_name}\n\n**Final Score:** {score} / 6")
            
            if score == 6:
                st.balloons()
                st.success("Outstanding! You have a solid grasp of welding metallurgy and process control.")
            elif score >= 4:
                st.warning("Good job! But there's still some room for improvement. Review the theory tabs for the questions you missed.")
            else:
                st.error("Keep studying! Please review the Comprehensive Theory section carefully before retaking the test.")
