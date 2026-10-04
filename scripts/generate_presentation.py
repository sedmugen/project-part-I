import os
import pptx
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_OUTPUT = os.path.join(REPO_ROOT, "05_Defense_Presentation", "DailyKhata_Presentation.pptx")

def build_presentation(output_path=DEFAULT_OUTPUT):
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Typography & Palette: Strict B&W + 1 Accent Color (Deep Emerald Green)
    FONT_NAME = "Calibri"
    COLOR_BG = RGBColor(255, 255, 255)
    COLOR_BLACK = RGBColor(17, 17, 17)
    COLOR_DARK = RGBColor(34, 34, 34)
    COLOR_MUTED = RGBColor(100, 100, 100)
    COLOR_ACCENT = RGBColor(0, 122, 90)       # Deep Emerald Green
    COLOR_CARD_BG = RGBColor(248, 249, 250)   # Clean subtle surface
    COLOR_CARD_BORDER = RGBColor(220, 224, 230)
    COLOR_BOX_LABEL = RGBColor(80, 80, 80)

    def set_slide_background(slide, color):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_header(slide, title_text, category_tag=None):
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.733), Inches(1.1))
        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        if category_tag:
            p_tag = tf.paragraphs[0]
            p_tag.text = category_tag.upper()
            p_tag.font.name = FONT_NAME
            p_tag.font.size = Pt(11)
            p_tag.font.bold = True
            p_tag.font.color.rgb = COLOR_ACCENT
            p_tag.space_after = Pt(4)
            p_title = tf.add_paragraph()
        else:
            p_title = tf.paragraphs[0]
            
        p_title.text = title_text
        p_title.font.name = FONT_NAME
        p_title.font.size = Pt(28)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_BLACK

    def add_image_placeholder(slide, left, top, width, height, label_text, subtext=None):
        rect = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
        rect.fill.solid()
        rect.fill.fore_color.rgb = COLOR_CARD_BG
        rect.line.color.rgb = COLOR_CARD_BORDER
        rect.line.width = Pt(1.5)

        tf = rect.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_right = Inches(0.2)
        tf.margin_top = Inches(0.2)
        tf.margin_bottom = Inches(0.2)

        p = tf.paragraphs[0]
        p.text = f"[IMAGE PLACEHOLDER]\n{label_text}"
        p.alignment = PP_ALIGN.CENTER
        p.font.name = FONT_NAME
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = COLOR_BOX_LABEL

        if subtext:
            p2 = tf.add_paragraph()
            p2.text = subtext
            p2.alignment = PP_ALIGN.CENTER
            p2.font.name = FONT_NAME
            p2.font.size = Pt(10)
            p2.font.italic = True
            p2.font.color.rgb = COLOR_MUTED
            p2.space_before = Pt(6)

        return rect

    def set_speaker_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    # =========================================================================
    # SLIDE 1: Opening
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide1, COLOR_BG)

    # Left content box (Steve Jobs style minimal & huge text)
    left_box1 = slide1.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(6.8), Inches(4.8))
    tf1 = left_box1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

    p_badge1 = tf1.paragraphs[0]
    p_badge1.text = "FYP-I PROPOSAL DEFENSE"
    p_badge1.font.name = FONT_NAME
    p_badge1.font.size = Pt(12)
    p_badge1.font.bold = True
    p_badge1.font.color.rgb = COLOR_ACCENT
    p_badge1.space_after = Pt(16)

    p_brand1 = tf1.add_paragraph()
    p_brand1.text = "DailyKhata"
    p_brand1.font.name = FONT_NAME
    p_brand1.font.size = Pt(56)
    p_brand1.font.bold = True
    p_brand1.font.color.rgb = COLOR_BLACK
    p_brand1.space_after = Pt(28)

    p_quote1a = tf1.add_paragraph()
    p_quote1a.text = "Everyone tracks money."
    p_quote1a.font.name = FONT_NAME
    p_quote1a.font.size = Pt(32)
    p_quote1a.font.bold = True
    p_quote1a.font.color.rgb = COLOR_DARK
    p_quote1a.space_after = Pt(8)

    p_quote1b = tf1.add_paragraph()
    p_quote1b.text = "Nobody keeps doing it."
    p_quote1b.font.name = FONT_NAME
    p_quote1b.font.size = Pt(32)
    p_quote1b.font.bold = True
    p_quote1b.font.color.rgb = COLOR_ACCENT

    # Right side: placeholder for the 5-way montage
    add_image_placeholder(
        slide1,
        left=Inches(8.0), top=Inches(1.5), width=Inches(4.5), height=Inches(4.8),
        label_text="Montage: 5 Ways People Track Money in Pakistan",
        subtext="Photos showing handwritten notebook diary, phone notepad draft, crumpled grocery receipt, spreadsheet, and confusing finance app."
    )

    set_speaker_notes(
        slide1,
        "\"Everyone tries to track their daily spending, but almost everyone gives up after two weeks because manual upkeep is exhausting.\""
    )

    # =========================================================================
    # SLIDE 2: Problem Statement
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide2, COLOR_BG)
    add_header(slide2, "The Real Friction in Daily Expense Tracking", "Problem Statement")

    left_box2 = slide2.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(7.2), Inches(4.5))
    tf2 = left_box2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0

    lines2 = [
        ("Paper receipts fade and get lost.", COLOR_BLACK),
        ("Cash purchases go unrecorded.", COLOR_BLACK),
        ("Typing every item by hand is too much work.", COLOR_ACCENT)
    ]
    for i, (line_text, color) in enumerate(lines2):
        p = tf2.paragraphs[0] if i == 0 else tf2.add_paragraph()
        p.text = line_text
        p.font.name = FONT_NAME
        p.font.size = Pt(30)
        p.font.bold = True
        p.font.color.rgb = color
        p.space_after = Pt(32)

    add_image_placeholder(
        slide2,
        left=Inches(8.4), top=Inches(1.8), width=Inches(4.1), height=Inches(4.8),
        label_text="Photo: Faded Thermal Receipt & Cash",
        subtext="Close-up photograph of a faded supermarket thermal paper receipt lying next to Pakistani rupee cash notes."
    )

    set_speaker_notes(
        slide2,
        "\"When recording every rupee feels like homework, your expense history stays broken, incomplete, and useless.\""
    )

    # =========================================================================
    # SLIDE 3: Vision and Scope
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide3, COLOR_BG)
    add_header(slide3, "Turning Chaos into Structured Intelligence", "Product Vision & Scope")

    left_box3 = slide3.shapes.add_textbox(Inches(0.8), Inches(1.9), Inches(7.4), Inches(4.8))
    tf3 = left_box3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_top = tf3.margin_right = tf3.margin_bottom = 0

    vision_points = [
        ("Snap a receipt. Speak a cash ride.", Pt(26), COLOR_DARK, False),
        ("Clean double-entry accounts behind simple words.", Pt(26), COLOR_DARK, False),
        ("Instant answers from your own records.", Pt(26), COLOR_DARK, False),
        ("From Khata to Knowledge.", Pt(34), COLOR_ACCENT, True)
    ]
    for i, (text, size, color, is_bold) in enumerate(vision_points):
        p = tf3.paragraphs[0] if i == 0 else tf3.add_paragraph()
        p.text = text
        p.font.name = FONT_NAME
        p.font.size = size
        p.font.bold = True if is_bold else False
        p.font.color.rgb = color
        p.space_after = Pt(22)

    add_image_placeholder(
        slide3,
        left=Inches(8.6), top=Inches(1.8), width=Inches(3.9), height=Inches(4.8),
        label_text="UI Mockup: DailyKhata in Action",
        subtext="Confirmed grocery bill transforming into organized categories and clean monthly spending totals."
    )

    set_speaker_notes(
        slide3,
        "\"DailyKhata turns scattered cash and paper expenses into structured financial intelligence, giving everyday people instant clarity over their money.\""
    )

    # Helper for 2-column card slides
    def create_two_column_cards(slide, header_title, header_tag, col1_title, col1_items, col2_title, col2_items, image_caption=None):
        add_header(slide, header_title, header_tag)

        # Total available width: 13.333 - 1.6 = 11.733 inches
        col_w = Inches(5.6)
        col1_x = Inches(0.8)
        col2_x = Inches(6.933)
        top_y = Inches(1.8)
        card_h = Inches(5.1)

        # Column 1 Box
        card1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col1_x, top_y, col_w, card_h)
        card1.fill.solid()
        card1.fill.fore_color.rgb = COLOR_CARD_BG
        card1.line.color.rgb = COLOR_CARD_BORDER
        card1.line.width = Pt(1)
        tf_c1 = card1.text_frame
        tf_c1.word_wrap = True
        tf_c1.margin_left = tf_c1.margin_right = Inches(0.3)
        tf_c1.margin_top = Inches(0.25)
        tf_c1.margin_bottom = Inches(0.2)

        p_h1 = tf_c1.paragraphs[0]
        p_h1.text = col1_title
        p_h1.font.name = FONT_NAME
        p_h1.font.size = Pt(15)
        p_h1.font.bold = True
        p_h1.font.color.rgb = COLOR_ACCENT
        p_h1.space_after = Pt(8)

        for item in col1_items:
            p = tf_c1.add_paragraph()
            p.text = f"•  {item}"
            p.font.name = FONT_NAME
            p.font.size = Pt(11)
            p.font.color.rgb = COLOR_BLACK
            p.space_after = Pt(5)

        # Column 2 Box
        card2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col2_x, top_y, col_w, card_h)
        card2.fill.solid()
        card2.fill.fore_color.rgb = COLOR_CARD_BG
        card2.line.color.rgb = COLOR_CARD_BORDER
        card2.line.width = Pt(1)
        tf_c2 = card2.text_frame
        tf_c2.word_wrap = True
        tf_c2.margin_left = tf_c2.margin_right = Inches(0.3)
        tf_c2.margin_top = Inches(0.25)
        tf_c2.margin_bottom = Inches(0.2)

        p_h2 = tf_c2.paragraphs[0]
        p_h2.text = col2_title
        p_h2.font.name = FONT_NAME
        p_h2.font.size = Pt(15)
        p_h2.font.bold = True
        p_h2.font.color.rgb = COLOR_ACCENT
        p_h2.space_after = Pt(8)

        for item in col2_items:
            p = tf_c2.add_paragraph()
            p.text = f"•  {item}"
            p.font.name = FONT_NAME
            p.font.size = Pt(11)
            p.font.color.rgb = COLOR_BLACK
            p.space_after = Pt(5)

    # =========================================================================
    # SLIDE 4A: Core Engine (Must Have)
    # =========================================================================
    slide4a = prs.slides.add_slide(blank_layout)
    set_slide_background(slide4a, COLOR_BG)

    col1_4a = [
        "Secure account registration and session login (FR-AUTH-01 to 03)",
        "Manual quick form for cash expenses without receipts (FR-CAP-01)",
        "Quick text parsing for casual cash expenses (FR-CAP-02)",
        "Voice expense entry with editable transcript review (FR-CAP-03)",
        "Camera photo and receipt image upload (FR-OCR-01)",
        "Structured extraction: store, date, items, prices, discounts (FR-OCR-02)",
        "Mandatory user review and edit screen before saving (FR-OCR-03)"
    ]
    col2_4a = [
        "Auto-categorisation with Pakistani labels like Ration (FR-CAT-01)",
        "Internal Chart of Accounts with category mapping (FR-CAT-02)",
        "Balanced double-entry foundation: debits equal credits (FR-CAT-03)",
        "Multi-tier product identity preserving brands (FR-PROD-01)",
        "Net unit price tracking after line discounts (FR-PROD-02)",
        "Equivalent-unit price comparison across pack sizes (FR-PROD-03)",
        "Purchase-line records with dedicated product ledger (FR-PROD-04)"
    ]
    create_two_column_cards(
        slide4a,
        "Must Have: Capture, Accounting & Product Intelligence",
        "Functional Requirements (Core Engine)",
        "Multi-Modal Capture & OCR",
        col1_4a,
        "Accounting Foundation & Products",
        col2_4a
    )
    set_speaker_notes(
        slide4a,
        "\"Our core engine takes receipts, text, or voice, insists that you confirm the numbers, and stores every line item in balanced double-entry accounts.\""
    )

    # =========================================================================
    # SLIDE 4B: Management & Insights (Must Have)
    # =========================================================================
    slide4b = prs.slides.add_slide(blank_layout)
    set_slide_background(slide4b, COLOR_BG)

    col1_4b = [
        "Confirmed expense ledger sorted by purchase date (FR-LED-01)",
        "Search and filtering by store, item, date and price (FR-LED-02)",
        "Consistent editing and deletion across all totals (FR-LED-03)",
        "Monthly spending totals and visual dashboard (FR-LED-04)",
        "Set, edit and delete monthly overall and category budgets (FR-BUD-01)",
        "Real-time spent, remaining and percent-used tracking (FR-BUD-02)",
        "In-app warning alerts at 80% and exceeded alerts at 100% (FR-BUD-03)"
    ]
    col2_4b = [
        "Available to spend: budget minus spent minus unpaid bills (FR-BUD-04)",
        "Track one-off upcoming payments with due dates (FR-UPAY-01)",
        "Unpaid bills excluded from expenses but deduct spendable funds (FR-UPAY-02)",
        "One-click conversion to expense draft upon payment (FR-UPAY-03)",
        "Visual past-due flags without auto-posting (FR-UPAY-04)",
        "Grounded, read-only AI Assistant answering spending questions (FR-AI-01 to 04)"
    ]
    create_two_column_cards(
        slide4b,
        "Must Have: History, Budgets, Obligations & AI Assistant",
        "Functional Requirements (Management & Insights)",
        "Ledger & Monthly Budgeting",
        col1_4b,
        "Upcoming Obligations & AI Assistant",
        col2_4b
    )
    set_speaker_notes(
        slide4b,
        "\"You get proactive monthly budgets, dynamic available-to-spend tracking, upcoming bill reminders, and a conversational assistant that knows your records.\""
    )

    # =========================================================================
    # SLIDE 4C: Extensions (Should Have & Could Have)
    # =========================================================================
    slide4c = prs.slides.add_slide(blank_layout)
    set_slide_background(slide4c, COLOR_BG)

    col1_4c = [
        "English and Urdu bilingual interface with RTL layout (FR-OPT-02)",
        "CSV and PDF transaction export with sanitized fields (FR-OPT-03)",
        "Copy previous month's budget forward (FR-BUD-05)",
        "Custom labels for predefined categories (FR-OPT-04)",
        "Visual spending charts and category graphs (FR-OPT-05)",
        "Dedicated month-to-month comparison screen (FR-OPT-06)",
        "Long-term receipt photo image archive (FR-OPT-07)"
    ]
    col2_4c = [
        "User-created custom categories and mappings (FR-OPT-08)",
        "Offline draft queuing on device (FR-OPT-09)",
        "Local expense logging reminder notifications (FR-OPT-10)",
        "Exportable summary for family review (FR-OPT-11)"
    ]
    create_two_column_cards(
        slide4c,
        "Secondary Scope: Localization, Exports & Smart Extras",
        "Functional Requirements (Extensions)",
        "Should Have (Deliverable 2 Candidates)",
        col1_4c,
        "Could Have (Future Roadmap)",
        col2_4c
    )
    set_speaker_notes(
        slide4c,
        "\"Everything essential is Must Have, while Urdu localization, exports, and offline drafts form our secondary delivery tiers.\""
    )

    # =========================================================================
    # SLIDE 5: Requirement Elicitation
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide5, COLOR_BG)
    add_header(slide5, "Four Rigorous Research Techniques", "Requirement Elicitation")

    left_w5 = Inches(7.4)
    top_y5 = Inches(1.8)
    h5 = Inches(5.1)

    # 4 distinct horizontal cards on left
    card_h5 = Inches(1.15)
    gap5 = Inches(0.15)

    elicitation_items = [
        ("22 Interviews & Surveys", "To uncover why users abandon tracking apps within two weeks.", COLOR_ACCENT),
        ("Point-of-Sale Observation", "To see how unrecorded cash purchases and small receipts slip away.", COLOR_BLACK),
        ("Competitor App Testing", "To expose missing staple price histories and rigid foreign categories.", COLOR_BLACK),
        ("Engineering Document Analysis", "To design balanced double-entry accounting and safe AI grounding.", COLOR_BLACK)
    ]

    for idx, (title_t, desc_t, tag_color) in enumerate(elicitation_items):
        y_pos = top_y5 + idx * (card_h5 + gap5)
        rect = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y_pos, left_w5, card_h5)
        rect.fill.solid()
        rect.fill.fore_color.rgb = COLOR_CARD_BG
        rect.line.color.rgb = COLOR_CARD_BORDER
        rect.line.width = Pt(1)

        tf = rect.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.18)
        tf.margin_bottom = Inches(0.15)

        p1 = tf.paragraphs[0]
        p1.text = title_t
        p1.font.name = FONT_NAME
        p1.font.size = Pt(14)
        p1.font.bold = True
        p1.font.color.rgb = tag_color
        p1.space_after = Pt(3)

        p2 = tf.add_paragraph()
        p2.text = desc_t
        p2.font.name = FONT_NAME
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_DARK

    add_image_placeholder(
        slide5,
        left=Inches(8.5), top=top_y5, width=Inches(4.0), height=h5,
        label_text="Photo: Field Research & Grocery Receipts",
        subtext="Field photo of receipt collection, shopper interviews, and POS cash observation."
    )

    set_speaker_notes(
        slide5,
        "\"We based our design on real friction uncovered across 22 interviews, shop observation, competitor audits, and strict accounting rules.\""
    )

    # =========================================================================
    # SLIDE 6: Target Market & Personas
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide6, COLOR_BG)
    add_header(slide6, "Grounding Features in Real User Workflows", "Target Market & Personas")

    # 3 primary persona cards
    p_card_w = Inches(3.75)
    p_card_gap = Inches(0.24)
    p_top = Inches(1.8)
    p_h = Inches(4.0)

    personas = [
        ("Ayesha Tariq", "Age 34 • Homemaker & Grocery Manager",
         "Weekly Supermarket & Kiryana Shopper",
         "Tracks grocery receipts, staple price inflation (atta, cooking oil, milk), and cash kitchen expenses. Needs automated line extraction and equivalent-unit price tracking.",
         "[PHOTO: Ayesha Tariq]"),
        ("Bilal Ahmed", "Age 27 • Salaried Tech Professional",
         "Digital & Card First Spender",
         "Needs zero-friction month-end reconciliation, category budget caps, upcoming rent and utility bill alerts, and conversational queries across historical records.",
         "[PHOTO: Bilal Ahmed]"),
        ("Hamza Sheikh", "Age 21 • University Student",
         "Cash Intensive Daily Spender",
         "Daily canteen meals, public rides, and shared book purchases. Never collects paper receipts. Needs instant voice entry and fast text parsing on the go.",
         "[PHOTO: Hamza Sheikh]")
    ]

    for idx, (name, role, tag, bio, photo_lbl) in enumerate(personas):
        x_pos = Inches(0.8) + idx * (p_card_w + p_card_gap)
        card = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x_pos, p_top, p_card_w, p_h)
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = COLOR_CARD_BORDER
        card.line.width = Pt(1)

        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.22)
        tf.margin_top = Inches(0.22)
        tf.margin_bottom = Inches(0.18)

        p0 = tf.paragraphs[0]
        p0.text = photo_lbl
        p0.font.name = FONT_NAME
        p0.font.size = Pt(10)
        p0.font.bold = True
        p0.font.color.rgb = COLOR_MUTED
        p0.space_after = Pt(8)

        p1 = tf.add_paragraph()
        p1.text = name
        p1.font.name = FONT_NAME
        p1.font.size = Pt(18)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_BLACK
        p1.space_after = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = role
        p2.font.name = FONT_NAME
        p2.font.size = Pt(10)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_ACCENT
        p2.space_after = Pt(8)

        p3 = tf.add_paragraph()
        p3.text = tag
        p3.font.name = FONT_NAME
        p3.font.size = Pt(11)
        p3.font.bold = True
        p3.font.color.rgb = COLOR_DARK
        p3.space_after = Pt(8)

        p4 = tf.add_paragraph()
        p4.text = bio
        p4.font.name = FONT_NAME
        p4.font.size = Pt(10.5)
        p4.font.color.rgb = COLOR_DARK

    # Bottom bar for secondary personas
    sec_bar = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.05), Inches(11.733), Inches(0.85))
    sec_bar.fill.solid()
    sec_bar.fill.fore_color.rgb = COLOR_CARD_BG
    sec_bar.line.color.rgb = COLOR_CARD_BORDER
    sec_bar.line.width = Pt(1)
    tf_sec = sec_bar.text_frame
    tf_sec.word_wrap = True
    tf_sec.margin_left = tf_sec.margin_right = Inches(0.25)
    tf_sec.margin_top = Inches(0.14)
    tf_sec.margin_bottom = Inches(0.1)

    p_sec1 = tf_sec.paragraphs[0]
    p_sec1.text = "SECONDARY PERSONAS"
    p_sec1.font.name = FONT_NAME
    p_sec1.font.size = Pt(9.5)
    p_sec1.font.bold = True
    p_sec1.font.color.rgb = COLOR_ACCENT
    p_sec1.space_after = Pt(2)

    p_sec2 = tf_sec.add_paragraph()
    p_sec2.text = "Usman Raza (41, Independent Shopkeeper): Logs petty business cash separately from household expenses.  •  Zubair Hassan (Head of Household): Reviews consolidated monthly exports for family budgeting."
    p_sec2.font.name = FONT_NAME
    p_sec2.font.size = Pt(10.5)
    p_sec2.font.color.rgb = COLOR_BLACK

    set_speaker_notes(
        slide6,
        "\"We built DailyKhata for Ayesha managing her household groceries, Hamza logging campus cash, and Bilal reconciling his monthly salary.\""
    )

    # =========================================================================
    # SLIDE 7: Competitive Matrix
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide7, COLOR_BG)
    add_header(slide7, "Why Existing Apps Fall Short", "Competitive Matrix")

    # Table layout
    matrix_rows = [
        ("Pakistani Rupee (PKR) Focus", "Yes", "Yes", "Yes", "Yes", "No", "Yes"),
        ("Voice Cash Expense Entry", "Yes", "No", "Yes", "No", "Yes", "No"),
        ("Receipt Scanning (OCR)", "Yes", "Yes", "Yes", "Yes", "Yes", "Yes"),
        ("Extracted Purchase Line Items", "Yes", "No", "No", "Yes", "Yes", "No"),
        ("Text Entry Without Receipt", "Yes", "Yes", "Yes", "Yes", "Yes", "Yes"),
        ("Mandatory Pre-Save Review Screen", "Yes", "Yes", "Yes", "Yes", "Yes", "Yes"),
        ("Local Labels (e.g. Ration)", "Yes", "Yes", "No", "No", "No", "No"),
        ("Product Price History Over Time", "Yes", "No", "No", "No", "Yes", "No"),
        ("Unit Price Comparison (per kg)", "Yes", "No", "No", "No", "No", "No"),
        ("Grounded AI Assistant on Records", "Yes", "No", "No", "Yes", "No", "No"),
        ("Monthly Category Budgets", "Yes", "No", "Yes", "Yes", "No", "Yes"),
        ("Upcoming Payments & Overdue Flags", "Yes", "No", "No", "No", "No", "Yes"),
        ("Balanced Double-Entry Foundation", "Yes", "No", "No", "No", "No", "No"),
    ]

    headers = [
        "Feature (Must Have Scope)",
        "DailyKhata\n(Proposed)",
        "Smart\nExpense",
        "Cortix\nSL",
        "Raqam",
        "Price\nDiary",
        "Spendee"
    ]

    num_rows = len(matrix_rows) + 1
    num_cols = len(headers)
    tbl_left = Inches(0.8)
    tbl_top = Inches(1.8)
    tbl_width = Inches(11.733)
    tbl_height = Inches(5.15)

    table_shape = slide7.shapes.add_table(num_rows, num_cols, tbl_left, tbl_top, tbl_width, tbl_height)
    tbl = table_shape.table

    tbl.columns[0].width = Inches(4.233)
    tbl.columns[1].width = Inches(1.50)
    for c in range(2, num_cols):
        tbl.columns[c].width = Inches(1.20)

    # Format header row
    for col_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_CARD_BG if col_idx != 1 else COLOR_ACCENT
        tf = cell.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.08)
        tf.margin_top = Inches(0.04)
        tf.margin_bottom = Inches(0.04)
        p = tf.paragraphs[0]
        p.text = h_text
        p.alignment = PP_ALIGN.LEFT if col_idx == 0 else PP_ALIGN.CENTER
        p.font.name = FONT_NAME
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255) if col_idx == 1 else COLOR_BLACK

    # Format data rows
    for r_idx, row_data in enumerate(matrix_rows):
        is_even = (r_idx % 2 == 0)
        row_bg = RGBColor(255, 255, 255) if is_even else COLOR_CARD_BG
        for c_idx, val in enumerate(row_data):
            cell = tbl.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            if c_idx == 1:
                cell.fill.fore_color.rgb = RGBColor(235, 247, 242) # subtle green tint
            else:
                cell.fill.fore_color.rgb = row_bg

            tf = cell.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_right = Inches(0.08)
            tf.margin_top = Inches(0.02)
            tf.margin_bottom = Inches(0.02)
            p = tf.paragraphs[0]
            p.text = val
            p.alignment = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER
            p.font.name = FONT_NAME
            p.font.size = Pt(9.5)

            if c_idx == 0:
                p.font.bold = True
                p.font.color.rgb = COLOR_BLACK
            elif c_idx == 1:
                p.font.bold = True
                p.font.color.rgb = COLOR_ACCENT
            else:
                p.font.bold = False
                p.font.color.rgb = COLOR_DARK if val == "Yes" else COLOR_MUTED

    set_speaker_notes(
        slide7,
        "\"Existing apps stop at static receipt totals; DailyKhata is the only app that decomposes your receipt into purchase lines, unit price history, and balanced double-entry accounts.\""
    )

    # =========================================================================
    # SLIDE 8: Feasibility & Close
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide8, COLOR_BG)
    add_header(slide8, "Why We Will Deliver on Schedule", "Project Feasibility & Close")

    left_box8 = slide8.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(7.4), Inches(5.0))
    tf8 = left_box8.text_frame
    tf8.word_wrap = True
    tf8.margin_left = tf8.margin_top = tf8.margin_right = tf8.margin_bottom = 0

    p_lead8 = tf8.paragraphs[0]
    p_lead8.text = "Feasible. Focused. Ready."
    p_lead8.font.name = FONT_NAME
    p_lead8.font.size = Pt(36)
    p_lead8.font.bold = True
    p_lead8.font.color.rgb = COLOR_ACCENT
    p_lead8.space_after = Pt(20)

    bullets8 = [
        "4 CS Students. 2 Semesters.",
        "Managed vision and language APIs.",
        "Fixed default Chart of Accounts.",
        "Zero banking API risks."
    ]
    for b in bullets8:
        p = tf8.add_paragraph()
        p.text = f"•  {b}"
        p.font.name = FONT_NAME
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = COLOR_BLACK
        p.space_after = Pt(12)

    p_close8 = tf8.add_paragraph()
    p_close8.text = "DailyKhata: Personal Finance That Actually Works."
    p_close8.font.name = FONT_NAME
    p_close8.font.size = Pt(24)
    p_close8.font.bold = True
    p_close8.font.color.rgb = COLOR_DARK
    p_close8.space_before = Pt(14)

    add_image_placeholder(
        slide8,
        left=Inches(8.5), top=Inches(1.8), width=Inches(4.0), height=Inches(5.0),
        label_text="DailyKhata Logo & Vision Brand Card",
        subtext="High-contrast app icon and closing mark on clean dark background."
    )

    set_speaker_notes(
        slide8,
        "\"By relying on proven managed APIs, an automated accounting core, and a clear scope fence, our four-student team is ready to deliver DailyKhata on schedule.\""
    )

    # Save presentation
    prs.save(output_path)
    print(f"Presentation successfully built and saved to: {os.path.abspath(output_path)}")

if __name__ == "__main__":
    build_presentation()
