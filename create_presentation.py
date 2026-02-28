from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def create_presentation():
    prs = Presentation()

    # Define Colors (Teal & Dark Blue theme)
    TEAL = RGBColor(0, 128, 128)
    DARK_BLUE = RGBColor(0, 51, 102)
    
    # Helper to add a slide with title and bullet points
    def add_slide(title_text, content_points):
        slide_layout = prs.slide_layouts[1] # Title and Content
        slide = prs.slides.add_slide(slide_layout)
        
        # Title
        title = slide.shapes.title
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = TEAL
        title.text_frame.paragraphs[0].font.bold = True
        
        # Content Body
        body = slide.shapes.placeholders[1]
        tf = body.text_frame
        tf.word_wrap = True
        
        for point in content_points:
            p = tf.add_paragraph()
            # Indentation logic
            if point.lstrip().startswith("-"):
                 p.level = 1
                 p.text = point.replace("-", "").strip()
            elif point.lstrip().startswith("*"):
                 p.level = 2
                 p.text = point.replace("*", "").strip()
            else:
                 p.level = 0
                 p.text = point
            
            p.font.size = Pt(20)
            p.space_after = Pt(10)

    # --- Slide 1: Title Slide ---
    slide_layout = prs.slide_layouts[0] 
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.shapes.placeholders[1]
    
    title.text = "Towards Collective Intelligence in Agriculture"
    subtitle.text = "Deep Reinforcement Learning & Digital Twins for Efficient Irrigation Management\n\nBased on: El Hachimi et al., Energy Nexus 20 (2025)\nPresented by: [Your Name]"
    
    title.text_frame.paragraphs[0].font.color.rgb = TEAL
    title.text_frame.paragraphs[0].font.bold = True

    # --- Slide 2: Problem / Research Question ---
    add_slide("The Problem: Optimization in Scarcity", [
        "Context: Water scarcity in semi-arid regions (e.g., Morocco's Tensift Basin).",
        "The Conflict:",
        "  - Traditional Open-Channel Systems (OCIS) are rigid and inefficient.",
        "  - Modern On-Farm Systems (Drip) require expensive pressurized infrastructure.",
        "The Crisis:",
        "  - Shift to individual drip irrigation depletes groundwater.",
        "  - Abandoning legacy canals wastes massive public investment.",
        "Research Question:",
        "  - How can we optimize existing collective infrastructure using modern AI?",
        "  - Can we shift from individual competition to 'Collective Intelligence'?"
    ])

    # --- Slide 3: Methodology / Approach ---
    add_slide("Methodology: The Intelligent Framework", [
        "Core Concept: An AI Agent manages the 'Commons' via a Digital Twin.",
        "1. The Digital Twin (The World):",
        "  - Biophysical: AquaCrop Model (Simulates crop growth & water needs).",
        "  - Hydraulic: Graph Theory (Simulates canal network flow limits).",
        "2. The Agent (The Brain):",
        "  - Algorithm: Deep Deterministic Policy Gradient (DDPG).",
        "  - Action: Deciding optimal Sowing Dates for 32 fields.",
        "  - Why? Staggering sowing offsets peak water demand.",
        "Comparison Baseline: Genetic Algorithms (GA) vs. DDPG Agent."
    ])

    # --- Slide 4: Key Findings (Quantitative) ---
    add_slide("Key Findings: AI Superiority", [
        "Deep RL (DDPG) outperformed Genetic Algorithms (GA):",
        "  - Yield Increase: +4.69% (14,206 tons vs 13,569 tons baseline).",
        "  - Efficiency: Water Use Efficiency (WUE) of 1.95 (vs 1.93 for GA).",
        "Reliability & Constraints:",
        "  - DDPG: 0 Deficit Fields, 0 Hydraulic Violations.",
        "  - GA: 5 Deficit Fields, Failed hydraulic constraints.",
        "Training Efficiency:",
        "  - DDPG learned in ~9 hours vs. GA took ~34 hours.",
        "  - GA stagnated at local optima; DDPG continued to learn."
    ])

    # --- Slide 5: Impact & Value ---
    add_slide("Why It Matters: Collective Intelligence", [
        "1. Real-World Equity:",
        "  - Eliminated water stress for all farmers, including 'tail-end' users.",
        "  - Replaces 'First-Come, First-Served' chaos with coordinated equity.",
        "2. Scalability:",
        "  - Transfer Learning: The agent learns the 'physics,' not just the schedule.",
        "  - Can be deployed to other regions without training from scratch.",
        "3. Policy Impact:",
        "  - Provides a blueprint for modernizing legacy infrastructure without rebuilding it.",
        "  - Demonstrates that software (Intelligence) can solve hardware limitations."
    ])

    # --- Slide 6: Future Work ---
    add_slide("Future Directions", [
        "Addressing the 'Sim2Real' Gap:",
        "  - Enhancing Digital Twin fidelity with real-time IoT sensors.",
        "Generative AI Integration:",
        "  - Using Transformer models to generate diverse weather scenarios.",
        "  - Exploring 'What-If' climate extremes (heatwaves, droughts).",
        "Crop Diversity:",
        "  - Expanding beyond Monoculture (Wheat) to Polyculture (Olives, Citrus).",
        "Socio-Economic Factors:",
        "  - Incentivizing farmer adoption (Insurance, Subsidies)."
    ])

    save_path = r'c:\Users\Lenovo\agent\Collective_Intelligence_Presentation.pptx'
    prs.save(save_path)
    print(f"Presentation saved to: {save_path}")

if __name__ == "__main__":
    create_presentation()
