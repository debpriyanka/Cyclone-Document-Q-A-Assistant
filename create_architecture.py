
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor


prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)


# ---------- Helper functions ----------

def add_title(slide, title, subtitle):
    box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.25), Inches(12.3), Inches(0.7)
    )
    tf = box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(25)
    p.font.bold = True
    p.font.color.rgb = RGBColor(25, 55, 95)

    sub = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.95), Inches(12), Inches(0.4)
    )
    p = sub.text_frame.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(90, 90, 90)


def add_box(slide, x, y, w, h, title, detail, fill_color):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h)
    )

    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(*fill_color)
    shape.line.color.rgb = RGBColor(65, 85, 110)

    tf = shape.text_frame
    tf.clear()
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = title
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True
    p.font.size = Pt(13)
    p.font.color.rgb = RGBColor(25, 40, 60)

    p2 = tf.add_paragraph()
    p2.text = detail
    p2.alignment = PP_ALIGN.CENTER
    p2.font.size = Pt(9)
    p2.font.color.rgb = RGBColor(45, 55, 65)

    return shape


def add_arrow(slide, x1, y1, x2, y2):
    line = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT,
        Inches(x1), Inches(y1),
        Inches(x2), Inches(y2)
    )
    line.line.color.rgb = RGBColor(70, 90, 115)
    line.line.width = Pt(2)
    line.line.end_arrowhead = True


def add_section_label(slide, text, y):
    box = slide.shapes.add_textbox(
        Inches(0.5), Inches(y), Inches(12), Inches(0.35)
    )
    p = box.text_frame.paragraphs[0]
    p.text = text
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = RGBColor(25, 75, 125)


# ---------- Slide 1: Main RAG architecture ----------

slide = prs.slides.add_slide(prs.slide_layouts[6])

add_title(
    slide,
    "Cyclone Document Q&A Assistant",
    "Retrieval-Augmented Generation (RAG) – System Architecture"
)

add_section_label(slide, "STAGE 1: DOCUMENT INDEXING (OFFLINE)", 1.45)

top_y = 2.05
box_w = 1.85
box_h = 1.15
gap = 0.25
start_x = 0.5

index_nodes = [
    ("PDF Documents", "11 technical PDFs"),
    ("Text Extraction", "PyPDF\nPage-wise text"),
    ("Chunking", "800 characters\n150 overlap"),
    ("Embeddings", "MiniLM-L6-v2\n384 dimensions"),
    ("Vector Index", "FAISS\nIndexFlatIP"),
    ("Metadata", "Filename\nPage number")
]

positions = []

for i, (title, detail) in enumerate(index_nodes):
    x = start_x + i * (box_w + gap)
    add_box(
        slide, x, top_y, box_w, box_h,
        title, detail, (220, 235, 250)
    )
    positions.append(x)

for i in range(len(positions) - 1):
    add_arrow(
        slide,
        positions[i] + box_w,
        top_y + box_h / 2,
        positions[i + 1],
        top_y + box_h / 2
    )


add_section_label(slide, "STAGE 2: QUESTION ANSWERING (ONLINE)", 3.75)

bottom_y = 4.35
qa_nodes = [
    ("User Question", "Natural-language\nquery"),
    ("Question Embedding", "MiniLM\n384 dimensions"),
    ("Similarity Search", "FAISS\nTop 20 chunks"),
    ("Answer Selection", "Sentence ranking\nRelevance threshold"),
    ("Final Answer", "Selected sentences\nPDF + page citations")
]

qa_w = 2.25
qa_gap = 0.25
qa_start = 0.5
qa_positions = []

for i, (title, detail) in enumerate(qa_nodes):
    x = qa_start + i * (qa_w + qa_gap)
    add_box(
        slide, x, bottom_y, qa_w, box_h,
        title, detail, (225, 245, 230)
    )
    qa_positions.append(x)

for i in range(len(qa_positions) - 1):
    add_arrow(
        slide,
        qa_positions[i] + qa_w,
        bottom_y + box_h / 2,
        qa_positions[i + 1],
        bottom_y + box_h / 2
    )


# Connection from indexing stage to retrieval stage
add_arrow(slide, 8.3, 3.2, 7.9, 4.25)

# Footer
footer = slide.shapes.add_textbox(
    Inches(0.5), Inches(6.15), Inches(12), Inches(0.45)
)
p = footer.text_frame.paragraphs[0]
p.text = (
    "Technology: Python | PyPDF | Sentence Transformers | FAISS | Streamlit"
)
p.alignment = PP_ALIGN.CENTER
p.font.size = Pt(11)
p.font.color.rgb = RGBColor(80, 80, 80)


# ---------- Slide 2: Scalability architecture ----------

slide = prs.slides.add_slide(prs.slide_layouts[6])

add_title(
    slide,
    "Scalability and Production Deployment",
    "Proposed improvements for 10x document growth and 100+ concurrent users"
)

scale_nodes = [
    (0.7, 1.8, "Document Storage",
     "Cloud object storage\nPersistent metadata database"),
    (4.0, 1.8, "Processing Pipeline",
     "Batch embeddings\nAsynchronous ingestion"),
    (7.3, 1.8, "Vector Database",
     "FAISS IVF / HNSW\nQdrant or Milvus"),
    (10.2, 1.8, "API Backend",
     "FastAPI\nMultiple workers")
]

for x, y, title, detail in scale_nodes:
    add_box(
        slide, x, y, 2.4, 1.2,
        title, detail, (235, 235, 250)
    )

for i in range(len(scale_nodes) - 1):
    add_arrow(
        slide,
        scale_nodes[i][0] + 2.4,
        2.4,
        scale_nodes[i + 1][0],
        2.4
    )

add_box(
    slide, 1.0, 4.2, 3.0, 1.15,
    "Caching",
    "Frequently asked questions\nand repeated results",
    (225, 245, 230)
)

add_box(
    slide, 5.1, 4.2, 3.0, 1.15,
    "Load Balancer",
    "Distributes requests\nacross application instances",
    (225, 245, 230)
)

add_box(
    slide, 9.2, 4.2, 3.0, 1.15,
    "Monitoring",
    "Latency, errors, usage\nand retrieval quality",
    (225, 245, 230)
)

note = slide.shapes.add_textbox(
    Inches(0.8), Inches(6.0), Inches(11.8), Inches(0.6)
)
p = note.text_frame.paragraphs[0]
p.text = (
    "Additional improvements: authentication, rate limiting, "
    "asynchronous requests, persistent indexes and horizontal scaling."
)
p.font.size = Pt(11)
p.alignment = PP_ALIGN.CENTER

# ---------- Save presentation ----------

output_file = "architecture_diagram.pptx"
prs.save(output_file)

print("Architecture presentation created successfully!")
print("Saved as:", output_file)
