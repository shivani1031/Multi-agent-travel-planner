from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT

def create_pitch_deck():
    doc = SimpleDocTemplate("Multi_Agent_Travel_Planner_Pitch_Deck.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=36,
        textColor=colors.HexColor('#2E4053'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=24,
        textColor=colors.HexColor('#3498DB'),
        spaceAfter=20,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=28,
        textColor=colors.HexColor('#2E4053'),
        spaceAfter=15,
        spaceBefore=20
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#34495E'),
        spaceAfter=12,
        leading=16
    )
    
    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#34495E'),
        spaceAfter=8,
        leftIndent=20,
        leading=14
    )

    # Slide 1: Title
    story.append(Spacer(2, inch))
    story.append(Paragraph("TravelAI Pro", title_style))
    story.append(Paragraph("Multi-Agent Travel Planning System", subtitle_style))
    story.append(Paragraph("Powered by LangGraph & AI Agents", ParagraphStyle('tag', parent=styles['Normal'], fontSize=14, textColor=colors.HexColor('#7F8C8D'), alignment=TA_CENTER, spaceAfter=20)))
    story.append(Spacer(1, inch))
    story.append(PageBreak())

    # Slide 2: Problem
    story.append(Paragraph("The Problem", heading_style))
    story.append(Paragraph("Travel planning is complex and time-consuming:", body_style))
    story.append(Paragraph("• Hours spent researching flights, hotels, and activities", bullet_style))
    story.append(Paragraph("• Multiple websites and apps to cross-check information", bullet_style))
    story.append(Paragraph("• Outdated or inaccurate information from static sources", bullet_style))
    story.append(Paragraph("• No personalized recommendations based on preferences", bullet_style))
    story.append(Paragraph("• Difficult to manage budgets and track expenses", bullet_style))
    story.append(Spacer(0.5, inch))
    story.append(Paragraph("Travelers need a smarter, AI-powered solution.", body_style))
    story.append(PageBreak())

    # Slide 3: Solution
    story.append(Paragraph("Our Solution", heading_style))
    story.append(Paragraph("TravelAI Pro: An intelligent multi-agent travel planning system", body_style))
    story.append(Spacer(0.3, inch))
    story.append(Paragraph("Key Features:", body_style))
    story.append(Paragraph("• <b>AI-Powered Planning</b> - Multiple specialized agents work together", bullet_style))
    story.append(Paragraph("• <b>Real-Time Data</b> - Live flight, hotel, and weather information", bullet_style))
    story.append(Paragraph("• <b>Personalized Itineraries</b> - Tailored to your preferences and budget", bullet_style))
    story.append(Paragraph("• <b>Human-in-the-Loop</b> - Review and approve before finalizing", bullet_style))
    story.append(Paragraph("• <b>Source Citations</b> - Verify all information with direct links", bullet_style))
    story.append(Paragraph("• <b>One-Click Planning</b> - Get complete trip plans in seconds", bullet_style))
    story.append(PageBreak())

    # Slide 4: How It Works
    story.append(Paragraph("How It Works", heading_style))
    story.append(Paragraph("Our multi-agent system uses LangGraph for intelligent coordination:", body_style))
    story.append(Spacer(0.3, inch))
    
    steps = [
        ["1. User Input", "Enter travel request (destination, duration, budget)"],
        ["2. Supervisor Agent", "Analyzes request and assigns specialized agents"],
        ["3. Flight Agent", "Searches real-time flight data with citations"],
        ["4. Hotel Agent", "Finds best accommodations with real-time data"],
        ["5. Weather Agent", "Provides current weather and forecasts"],
        ["6. Budget Agent", "Analyzes costs and suggests optimizations"],
        ["7. Itinerary Agent", "Creates detailed day-by-day plan"],
        ["8. Human Review", "User approves or requests revisions"],
        ["9. Final Plan", "Generates polished, ready-to-use itinerary"]
    ]
    
    table = Table(steps, colWidths=[2*inch, 4*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498DB')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ECF0F1')),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
    ]))
    story.append(table)
    story.append(PageBreak())

    # Slide 5: Technology Stack
    story.append(Paragraph("Technology Stack", heading_style))
    story.append(Paragraph("Built with cutting-edge AI and web technologies:", body_style))
    story.append(Spacer(0.3, inch))
    
    tech_data = [
        ["Core Framework", "LangGraph (Stateful AI Agent Orchestration)"],
        ["LLM Provider", "Groq (GPT-OSS 120B - High Performance)"],
        ["Search API", "Tavily (Real-time Web Search with Citations)"],
        ["Weather API", "OpenWeatherMap (Live Weather Data)"],
        ["Frontend", "Streamlit (Interactive Web Interface)"],
        ["Database", "PostgreSQL (State Persistence & Memory)"],
        ["Language", "Python 3.12"],
        ["AI Framework", "LangChain (LLM Integration)"]
    ]
    
    tech_table = Table(tech_data, colWidths=[2.5*inch, 3.5*inch])
    tech_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27AE60')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ECF0F1')),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
    ]))
    story.append(tech_table)
    story.append(PageBreak())

    # Slide 6: Market Opportunity
    story.append(Paragraph("Market Opportunity", heading_style))
    story.append(Paragraph("The global travel market is massive and growing:", body_style))
    story.append(Spacer(0.3, inch))
    story.append(Paragraph("<b>Market Size:</b>", body_style))
    story.append(Paragraph("• Global Travel & Tourism Market: $7.6 Trillion (2023)", bullet_style))
    story.append(Paragraph("• Online Travel Booking: $750 Billion annually", bullet_style))
    story.append(Paragraph("• AI in Travel Market: $1.2 Billion (2023)", bullet_style))
    story.append(Paragraph("• Expected to reach $12.5 Billion by 2030 (CAGR 25%)", bullet_style))
    story.append(Spacer(0.3, inch))
    story.append(Paragraph("<b>Target Segments:</b>", body_style))
    story.append(Paragraph("• Leisure travelers (70% of market)", bullet_style))
    story.append(Paragraph("• Business travelers requiring efficiency", bullet_style))
    story.append(Paragraph("• Travel agencies seeking AI tools", bullet_style))
    story.append(Paragraph("• Corporate travel management", bullet_style))
    story.append(PageBreak())

    # Slide 7: Business Model
    story.append(Paragraph("Business Model", heading_style))
    story.append(Paragraph("Multiple revenue streams for sustainable growth:", body_style))
    story.append(Spacer(0.3, inch))
    
    revenue_data = [
        ["Freemium Tier", "Free basic planning with limited features"],
        ["Premium Tier", "$9.99/month - Unlimited plans, advanced features"],
        ["Enterprise Tier", "Custom pricing for travel agencies & corporations"],
        ["API Access", "Pay-per-use for developers integrating our API"],
        ["Affiliate Revenue", "Commissions from hotel/flight bookings"],
        ["Partnerships", "B2B partnerships with airlines and hotel chains"]
    ]
    
    revenue_table = Table(revenue_data, colWidths=[2*inch, 4*inch])
    revenue_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E67E22')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ECF0F1')),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
    ]))
    story.append(revenue_table)
    story.append(PageBreak())

    # Slide 8: Competitive Advantage
    story.append(Paragraph("Competitive Advantage", heading_style))
    story.append(Paragraph("What sets us apart from competitors:", body_style))
    story.append(Spacer(0.3, inch))
    story.append(Paragraph("<b>vs. Traditional Travel Sites (Expedia, Booking.com):</b>", body_style))
    story.append(Paragraph("• Multi-agent AI vs. static search results", bullet_style))
    story.append(Paragraph("• Personalized itineraries vs. generic recommendations", bullet_style))
    story.append(Paragraph("• Real-time data with citations vs. potentially outdated info", bullet_style))
    story.append(Spacer(0.2, inch))
    story.append(Paragraph("<b>vs. AI Travel Planners (ChatGPT, Claude):</b>", body_style))
    story.append(Paragraph("• Specialized agents vs. single general-purpose LLM", bullet_style))
    story.append(Paragraph("• Real-time data integration vs. knowledge cutoff limitations", bullet_style))
    story.append(Paragraph("• Source citations for verification vs. potential hallucinations", bullet_style))
    story.append(Paragraph("• Human-in-the-loop workflow vs. no user control", bullet_style))
    story.append(Spacer(0.2, inch))
    story.append(Paragraph("<b>Our Unique Edge:</b>", body_style))
    story.append(Paragraph("Stateful memory, guardrails, and human approval workflow ensure accuracy and trust.", bullet_style))
    story.append(PageBreak())

    # Slide 9: Roadmap
    story.append(Paragraph("Product Roadmap", heading_style))
    story.append(Paragraph("Our vision for the next 12-18 months:", body_style))
    story.append(Spacer(0.3, inch))
    
    roadmap_data = [
        ["Q1 2025", "Launch MVP with core features (Flight, Hotel, Weather agents)"],
        ["Q2 2025", "Add mobile app (iOS & Android) with real-time notifications"],
        ["Q3 2025", "Integrate restaurant booking and activity reservations"],
        ["Q4 2025", "Multi-language support for global markets"],
        ["Q1 2026", "Corporate travel management features"],
        ["Q2 2026", "AI-powered travel expense tracking and optimization"],
        ["Q3 2026", "Social features - share itineraries and travel with friends"],
        ["Q4 2026", "Enterprise API platform for partners"]
    ]
    
    roadmap_table = Table(roadmap_data, colWidths=[1.5*inch, 4.5*inch])
    roadmap_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#9B59B6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ECF0F1')),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
    ]))
    story.append(roadmap_table)
    story.append(PageBreak())

    # Slide 10: Call to Action
    story.append(Spacer(1.5, inch))
    story.append(Paragraph("Join Us in Revolutionizing Travel Planning", title_style))
    story.append(Spacer(0.5, inch))
    story.append(Paragraph("We're seeking:", body_style))
    story.append(Paragraph("• Strategic Partners", bullet_style))
    story.append(Paragraph("• Early Adopters", bullet_style))
    story.append(Paragraph("• Investment Opportunities", bullet_style))
    story.append(Spacer(0.5, inch))
    story.append(Paragraph("Contact Us:", body_style))
    story.append(Paragraph("Email: contact@travelaipro.com", ParagraphStyle('contact', parent=styles['Normal'], fontSize=14, textColor=colors.HexColor('#3498DB'), spaceAfter=10)))
    story.append(Paragraph("Website: www.travelaipro.com", ParagraphStyle('contact', parent=styles['Normal'], fontSize=14, textColor=colors.HexColor('#3498DB'), spaceAfter=10)))
    story.append(Spacer(1, inch))
    story.append(Paragraph("Thank You", subtitle_style))

    doc.build(story)
    print("Pitch deck PDF created successfully: Multi_Agent_Travel_Planner_Pitch_Deck.pdf")

if __name__ == "__main__":
    create_pitch_deck()
