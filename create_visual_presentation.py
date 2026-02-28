from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

def create_visual_presentation():
    prs = Presentation()
    
    # Image Paths - inferred from size
    # page_2_X2.png (3MB) is likely Figure 1 (Map)
    img_map = r"c:\Users\Lenovo\agent\extracted_images\page_2_X2.png" 
    # page_7_X2.png (419KB) is likely Figure 6 (Agent)
    img_agent = r"c:\Users\Lenovo\agent\extracted_images\page_7_X2.png" 
    # page_10_X2.png (282KB) is likely Figure 9 (Reward Curve)
    img_results_curve = r"c:\Users\Lenovo\agent\extracted_images\page_10_X2.png" 
    # page_12_X2.png (3.9MB) is likely Figure 12 (Maps)
    img_results_map = r"c:\Users\Lenovo\agent\extracted_images\page_12_X2.png" 

    def add_content_slide(title_text, content_list, image_path=None):
        """Creates a slide with Title, Bullet Points (Left), and Image (Right)"""
        slide_layout = prs.slide_layouts[1] # Title and Content
        slide = prs.slides.add_slide(slide_layout)
        
        # Title Styling
        title = slide.shapes.title
        title.text = title_text
        title.text_frame.paragraphs[0].font.bold = True
        title.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 51, 102) # Dark Blue

        # Content Handling
        body = slide.shapes.placeholders[1]
        tf = body.text_frame
        tf.word_wrap = True
        
        # If image exists, resize text area to left half
        if image_path and os.path.exists(image_path):
            body.width = Inches(4.5)
            body.top = Inches(1.5)
            body.left = Inches(0.5)
            
            # Add Image to Right Side
            left = Inches(5.5) # Increased gap (was 5.0)
            top = Inches(1.5)
            height = Inches(5.0)
            # Add picture with aspect ratio preserved
            slide.shapes.add_picture(image_path, left, top, height=height)

        # Add Text Points
        for point in content_list:
            p = tf.add_paragraph()
            p.text = point
            p.font.size = Pt(20) # Reduced from 24 to prevent overflow
            p.space_after = Pt(12)
            p.level = 0
            if point.startswith("-"):
                 p.level = 1
                 p.text = point.lstrip("- ")

    # --- Slide 1: Title Only ---
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = slide.shapes.title
    title.text = "Towards Collective Intelligence\nin Agriculture"
    subtitle = slide.shapes.placeholders[1]
    subtitle.text = "Visual Summary of El Hachimi et al. (2025)"

    # --- Slide 2: Problem ---
    add_content_slide("The Challenge: Water Scarcity", [
        "Traditional Canals are inefficient.",
        "Individual Drip Systems deplete aquifers.",
        "We need a Collective Solution.",
    ], img_map)

    # --- Slide 3: Methodology ---
    add_content_slide("AI Agent + Digital Twin", [
        "The Agent learns optimal sowing dates.",
        "The Digital Twin simulates growth.",
        "Goal: Maximizing yield under strict water constraints.",
    ], img_agent)

    # --- Slide 4: AI Learning Performance ---
    add_content_slide("Deep RL Learns Fast", [
        "DDPG Agent (Red) converged quickly.",
        "Genetic Algorithms (Blue) stagnated.",
        "Agent training took 9 hours (vs 34h for GA).",
    ], img_results_curve)

    # --- Slide 5: Spatial Results ---
    add_content_slide("Impact: Higher Yield, No Deficits", [
        "Left Map: Fixed Date (Low Yield).",
        "Right Map: Agent Optimized (High Yield).",
        "+4.69% Total Yield Increase.",
        "Zero Water Deficits reported.",
    ], img_results_map)

    # --- Slide 6: Conclusion ---
    add_content_slide("Why It Matters", [
        "Efficiency: Solves water scarcity with software, not hardware.",
        "Equity: Ensures fair water distribution for all.",
        "Scalability: Adaptable to other regions.",
    ])

    save_path = r'c:\Users\Lenovo\agent\Collective_Intelligence_Visual_v2.pptx'
    prs.save(save_path)
    print(f"Presentation saved to: {save_path}")

if __name__ == "__main__":
    create_visual_presentation()
