# =====================================================================
# PROJECT TITLE: GD Arena - Group Discussion Practice Simulator
# DESCRIPTION: A premium Python Tkinter desktop application for simulating
#              and evaluating Group Discussion (GD) sessions.
# =====================================================================

import tkinter as tk  # Import standard tkinter library for GUI widgets
from tkinter import messagebox  # Import messagebox widget for popup alerts
from tkinter import ttk  # Import ttk widgets for themed dropdowns
import random  # Import random module for shuffling turns and generating topics
from datetime import datetime  # Import datetime module to timestamp session logs

# =====================================================================
# THEME COLOR CONSTANTS (Exactly matching requested hex codes)
# =====================================================================
BG_PRIMARY = "#FDF6F0"  # warm blush ivory — main background
BG_CARD = "#FFFFFF"  # white — card surfaces
BG_ACCENT1 = "#EDE9F8"  # soft lavender — sidebar, panels
BG_ACCENT2 = "#E8F4F2"  # mint wash — highlight sections
BG_ACCENT3 = "#FEF0E6"  # peach wash — warm accents
BTN_PRIMARY = "#6C5CE7"  # rich violet — primary buttons
BTN_HOVER = "#5849C2"  # deeper violet on hover
BTN_SUCCESS = "#00B894"  # mint green — success/confirm buttons
BTN_DANGER = "#D63031"  # coral red — exit/end buttons
BTN_NEUTRAL = "#B2BEC3"  # muted gray — skip/secondary buttons
TEXT_DARK = "#2D3436"  # dark charcoal — headings
TEXT_MID = "#636E72"  # medium gray — body text
TEXT_LIGHT = "#B2BEC3"  # soft gray — placeholder/hints
BORDER = "#DFE6E9"  # subtle border gray
GOLD = "#FDCB6E"  # amber gold — leaderboard highlights

# =====================================================================
# BUTTON HOVER STYLE MAPPING DICTIONARY
# =====================================================================
COLOR_HOVERS = {
    BTN_PRIMARY: BTN_HOVER,  # Map rich violet to deeper violet hover
    BTN_SUCCESS: "#009473",  # Map success mint green to darker mint green
    BTN_DANGER: "#B52021",  # Map danger coral red to deeper crimson red
    BTN_NEUTRAL: "#95A5A6",  # Map neutral muted gray to darker gray
}  # End of COLOR_HOVERS dictionary

# =====================================================================
# FIXED DATA CONFIGURATIONS (Tuples & Database)
# =====================================================================
CRITERIA = (
    "Clarity",  # Speaking clear thoughts logically
    "Relevance",  # Staying focused on core topic
    "Confidence",  # Expressing thoughts with assurance
    "Participation",  # Contributing actively to discussion
    "Teamwork",  # Building on others' ideas and listening
)  # End of CRITERIA tuple definition

CATEGORIES = (
    "Social",  # Category 0
    "Technology",  # Category 1
    "Business",  # Category 2
    "Education",  # Category 3
    "Social Issues", #Category 4
    "Abstract",  # Category 5
    "Current Affairs", # Category 6
    "Political Topics", # Category 7
    "Environment", # Category 8
    "Youth & Career", # Category 9
    "Ethical & Moral Topics", # Category 10
    "Creative GD Topics", # Category 11 
)  # End of CATEGORIES tuple definition

TOPICS_DICT = {
    "Social": [
        "Social Media: Connecting People or Isolating Them?",  # Topic 1
        "Impact of Work from Home on Family Relations",  # Topic 2
        "Is Moral Education necessary in schools?",  # Topic 3
        "The Role of Youth in National Development",  # Topic 4
        "Impact of social media on mental health" #Topic 5
    ],  # End of Social topics list
    "Technology": [
        "Artificial Intelligence: A Threat or a Blessing?",  # Topic 1
        "Cryptocurrency: Future of Money or Just a Bubble?",  # Topic 2
        "Is technology making us less creative?",  # Topic 3
        "The Future of Virtual Reality in Education",  # Topic 4
        "Robotics replacing humans", #Topic 5
        "Future of electric vehicles", #Topic 6
        "Internet addiction", #Topic 7
    ],  # End of Technology topics list
    "Business": [
        "Gig Economy: Freedom for Workers or Exploitation?",  # Topic 1
        "Should unpaid internships be banned?",  # Topic 2
        "E-Commerce vs. Traditional Brick-and-Mortar Retail",  # Topic 3
        "Can businesses be successful while being 100% eco-friendly?",  # Topic 4
        "Globalization", #Topic 5
        "Digital payments revolution", #Topic 6
        "Impact of freelancing culture", #Topic 7
        "E-commerce growth", #Topic 8
    ],  # End of Business topics list
    "Education": [
        "Online Learning vs. Classroom Learning",  # Topic 1
        "Should exams be replaced with practical projects?",  # Topic 2
        "The importance of mental health education in schools",  # Topic 3
        "Should coding be made compulsory in elementary school?",  # Topic 4
        "Importance of skill-based education", #Topic 5
        "Marks vs knowledge", #Topic 6
        "NEP (National Education Policy)", #Topic 7
        "Should schools be responsible for moral education?", #Topic 8
        "Role of examinations in evaluating students", #Topic 9
        "Co-curricular activities in schools", #Topic 10
        "Competitive exams pressure", #Topic 11
        "Should physical education be compulsory in schools?", #Topic 12
    ],  # End of Education topics list
    "Abstract": [
        "Failure is the stepping stone to success",  # Topic 1
        "Red is better than Blue",  # Topic 2
        "Knowledge is more powerful than Action",  # Topic 3
        "Simplicity is the ultimate sophistication",  # Topic 4
        "Time is money", #Topic 5
        "Can money buy happiness?", #Topic 6
        "Is Earth in danger?", #Topic 7
        "Success is a journey, not a destination", #Topic 8
        "Is lying ever justified?", #Topic 9
    ],  # End of Abstract topics list
    "Current Affairs": [
        "Renewable Energy: The transition and its challenges",  # Topic 1
        "The impact of space tourism on future generations",  # Topic 2
        "Global cooperation on climate change: Success or Failure?",  # Topic 3
        "The role of digital payments in creating a cashless society",  # Topic 4
        "Digital India initiative", #Topic 5
        "Role of social media influencers", #Topic 6
        "Impact of AI in daily life", #Topic 7
        "World population growth", #Topic 8
        "Online education after COVID-19", #Topic 9
        "Women empowerment in India", #Topic 10
    ],  # End of Current Affairs topics list
    "Political Topics": [
        "Democracy in India",  # Topic 1
        "One Nation One Election",  # Topic 2
        "Role of youth in politics?",  # Topic 3
        "Freedom of speech",  # Topic 4
        "Electoral reforms", #Topic 5
        "Reservation Policy", #Topic 6
        "Media and politics", #Topic 7
        "Corruption in politics", #Topic 8              
    ], # End of Political topics list
    "Social Issues": [
        "Gender equality", #Topic 1
        "Mental health awareness", #Topic 2
        "Child labor", #Topic 3
        "Population explosion", #Topic 4
        "Poverty in India", #Topic 5
        "Effects of social media on teenagers", #Topic 6
        "Generation gap", #Topic 7
        "Impact of remote work", #Topic 8
        "Cyberbullying", #Topic 9
    ], # End of Social Issuestopics list
    "Environment": [
        "Plastic pollution", #Topic 1
        "Water conservation", #Topic 2
        "Sustainable development",   #Topic 3
        "Deforestation", #Topic 4
        "Electric vehicles and environment", #Topic 5
        "Urbanization and environmental impact", #Topic 6
        "Save wildlife campaigns", #Topic 7
        "Green technology", #Topic 8
        "Waste management", #Topic 9
    ], # End of Environment topics list
    "Youth & Career": [
        "Government jobs vs private jobs", #Topic 1
        "Importance of communication skills", #Topic 2
        "Leadership qualities", #Topic 3
        "Career after engineering", #Topic 4
        "Brain drain in India", #Topic 5
        "Importance of internships", #Topic 6
        "Time management for students", #Topic 7
        "Peer pressure", #Topic 8
        "Passion vs profession", #Topic 9
        "Multitasking among students", #Topic 10
    ], # End of Youth & Career topics list
    "Ethical & Moral Topics": [
        "Honesty is the best policy", #Topic 1
        "Ethics in business", #Topic 2
        "Is technology making us less human?", #Topic 3
        "Right vs wrong in modern society", #Topic 4
        "Importance of empathy", #Topic 5
        "Privacy vs security", #Topic 6
        "Ethical hacking", #Topic 7
        "Human values in corporate life", #Topic 8
        "Social responsibility of companies", #Topic 9
        "Truth always wins", #Topic 10
    ], # End of Ethical & Moral Topics topics list
    "Creative GD Topics": [
        "If you could create a new law, what would it be?", #Topic 1
        "If you could travel anywhere in time, when would you go?", #Topic 2
        "If you could have any superpower, what would it be?", #Topic 3
        "If you could change one thing about the world, what would it be?", #Topic 4
        "If you could meet any historical figure, who would it be?", #Topic 5
        "If you could invent anything, what would it be?", #Topic 6
        "If you could live in any fictional world, which one would it be?", #Topic 7
        "If you could have any job in the world, what would it be?", #Topic 8
        "If you could have any pet in the world, what would it be?", #Topic 9
        "If you could have any skill in the world, what would it be?", #Topic 10
        "If animals could talk", #Topic 11
        "Life without mobile phones", #Topic 12
        "Superpowers you would choose", #Topic 13
        "Which invention changed the world most?", #Topic 14
        "If I became Prime Minister for a day", #Topic 15
        "Aliens visiting Earth", #Topic 16
        "Social media influencers vs actors", #Topic 17
        "A day without electricity", #Topic 18
        "Future schools", #Topic 19
        "Living on Mars", #Topic 20
    ] # End of Creative GD Topics list   
}  # End of TOPICS_DICT topic database

TIPS_LIST = [
    "Start with a clear opening point to set the direction.",  # Tip 1
    "Listen actively to other speakers and take notes.",  # Tip 2
    "Do not interrupt; wait for your turn or a natural pause.",  # Tip 3
    "Disagree politely using constructive arguments.",  # Tip 4
    "Structure your thoughts: State, Explain, Example, Conclude.",  # Tip 5
    "Help the discussion move forward instead of repeating points.",  # Tip 6
]  # End of TIPS_LIST definition

PHRASE_LIST = [
    "In my opinion, we should also examine the economic impact of this...",  # Phrase 1
    "I agree with your point, but have we considered the long-term consequences?",  # Phrase 2
    "Let's look at this issue from a social perspective...",  # Phrase 3
    "To build upon what was just said, another critical aspect is...",  # Phrase 4
    "I respect your viewpoint, however, the practical challenges might be...",  # Phrase 5
    "Could you please elaborate on how this solution would be implemented?",  # Phrase 6
    "That is a valid concern, but the benefits seem to outweigh the risks...",  # Phrase 7
]  # End of PHRASE_LIST definition

# =====================================================================
# REUSABLE WIDGET AND CARD CREATOR FUNCTIONS
# =====================================================================
def make_button(parent, text, color, command, width=20):  # Reusable button builder function
    btn = tk.Button(parent, text=text, bg=color, fg="#FFFFFF", font=("Segoe UI", 11, "bold"), padx=20, pady=10, relief=tk.FLAT, cursor="hand2", activebackground=COLOR_HOVERS.get(color, color), activeforeground="#FFFFFF", bd=0, width=width, command=command)  # Create styled flat button with custom hover bg and click command action
    def on_enter(e):  # Event handler for hover entry
        btn.config(bg=COLOR_HOVERS.get(color, color))  # Change button background to hover color
    def on_leave(e):  # Event handler for hover exit
        btn.config(bg=color)  # Restore original button background color
    btn.bind("<Enter>", on_enter)  # Bind enter event to on_enter function
    btn.bind("<Leave>", on_leave)  # Bind leave event to on_leave function
    return btn  # Return the configured button widget

def create_card(parent, accent_color=None, bg_color=BG_CARD):  # Helper function to create floating cards
    card_border = tk.Frame(parent, bg=BORDER, padx=1, pady=1)  # Outer 1px border frame representing card boundary
    card = tk.Frame(card_border, bg=bg_color, padx=20, pady=20)  # Inner card frame containing the widget components
    if accent_color:  # If an accent strip color is provided for the card
        top_strip = tk.Frame(card, bg=accent_color, height=4)  # Create a 4px high decorative color strip
        top_strip.pack(fill="x", side="top", pady=(0, 15))  # Pack the strip at the top and add bottom margins
        top_strip.pack_propagate(False)  # Force the strip to respect the defined height constraint
    card.pack(fill="both", expand=True)  # Pack the inner frame to expand within the border wrapper
    return card_border, card  # Return both outer border and inner card widgets

# =====================================================================
# MAIN APPLICATION CONTROLLER
# =====================================================================
class GDArenaApp:  # Main application controller class
    def __init__(self, root):  # Constructor method to setup main window and state variables
        self.root = root  # Store window reference in instance variable
        self.root.title("GD Arena - Group Discussion Practice Simulator")  # Set window title
        self.root.geometry("1100x750")  # Set dimensions of the window to 1100 width and 750 height
        self.root.configure(bg=BG_PRIMARY)  # Set window background color to primary blush ivory
        self.root.resizable(True, True)  # Make window resizable on both axes
        
        # Center the window on the screen
        screen_width = self.root.winfo_screenwidth()  # Fetch screen width in pixels
        screen_height = self.root.winfo_screenheight()  # Fetch screen height in pixels
        x_coordinate = int((screen_width / 2) - (1100 / 2))  # Calculate centered x coordinate
        y_coordinate = int((screen_height / 2) - (750 / 2))  # Calculate centered y coordinate
        self.root.geometry(f"1100x750+{x_coordinate}+{y_coordinate}")  # Set centered position
        
        # Set ttk widget style properties
        self.style = ttk.Style()  # Initialize style object
        self.style.theme_use('clam')  # Base styling on 'clam' layout theme
        self.style.configure("TCombobox", fieldbackground=BG_CARD, background=BG_ACCENT1, foreground=TEXT_DARK)  # Style combobox colors
        
        # Application State Variables
        self.participant_names = []  # List to store participant names
        self.turn_order = []  # List to store speaker turn sequence
        self.current_speaker_index = 0  # Counter to track active speaker index
        self.selected_topic = ""  # Selected topic string
        self.selected_category = CATEGORIES[0]  # Selected category string, defaulting to Social
        self.participant_scores = {}  # Dictionary to store score ratings (name -> criteria -> int)
        self.participant_responses = {}  # Dictionary to store notes/points made (name -> string)
        self.timer_seconds = 60  # Initial countdown seconds per turn
        self.timer_active = False  # Timer activity flag
        self.timer_job = None  # Reference to standard after() callback
        self.session_time = ""  # Date and time stamp of simulator run
        self.order_var = tk.StringVar(value="Sequential")  # Setup default turn order variable
        
        # Container frame inside main window for screen transitions
        self.container = tk.Frame(self.root, bg=BG_PRIMARY)  # Create main container frame
        self.container.pack(fill="both", expand=True, padx=20, pady=20)  # Pack container frame
        
        # Initialize Home Screen on launch
        self.build_home_screen()  # Load the initial home page UI elements

    # =====================================================================
    # SCREEN SWITCHING HELPER METHOD
    # =====================================================================
    def show_screen(self, screen_build_func):  # Method to handle clearing frames and displaying new layout
        if self.timer_job:  # Check if there is a scheduled timer countdown callback
            self.root.after_cancel(self.timer_job)  # Cancel scheduled callback to stop execution
            self.timer_job = None  # Set timer job reference back to None
        self.timer_active = False  # Set timer status to False
        
        for widget in self.container.winfo_children():  # Loop through all widgets in main container
            widget.destroy()  # Delete active widget to clear the frame
            
        screen_build_func()  # Execute function parameter to render new screen layout

    # =====================================================================
    # SCREEN 1: HOME PAGE BUILDER
    # =====================================================================
    def build_home_screen(self):  # Method to construct Home Page layout
        self.container.grid_columnconfigure(0, weight=7)  # Configure column 0 to take 70% width
        self.container.grid_columnconfigure(1, weight=3)  # Configure column 1 to take 30% width
        self.container.grid_rowconfigure(0, weight=9)  # Configure main row 0 to expand
        self.container.grid_rowconfigure(1, weight=1)  # Configure footer row 1
        
        # Left Panel (70%) - Main Hero Section
        left_panel = tk.Frame(self.container, bg=BG_PRIMARY, padx=16, pady=12)  # Create left frame matching primary bg
        left_panel.grid(row=0, column=0, sticky="nsew")  # Position inside grid layout
        
        # Card border and frame for Hero Content
        hero_border, hero_card = create_card(left_panel, accent_color=BTN_PRIMARY)  # Create white floating card with violet top strip
        hero_border.pack(fill="both", expand=True, pady=10)  # Pack border frame
        
        # App logo text
        logo_label = tk.Label(hero_card, text="GD Arena", font=("Segoe UI", 36, "bold"), fg=BTN_PRIMARY, bg=BG_CARD)  # App title label
        logo_label.pack(anchor="w", pady=(20, 5))  # Pack aligned left with margins
        
        # Tagline
        tagline_label = tk.Label(hero_card, text="Practice. Speak. Improve.", font=("Segoe UI", 14, "italic"), fg=TEXT_MID, bg=BG_CARD)  # Tagline label
        tagline_label.pack(anchor="w", pady=(0, 15))  # Pack tagline label
        
        # Decorative divider line
        divider = tk.Frame(hero_card, bg=BTN_PRIMARY, height=2)  # 2px divider frame in primary button color
        divider.pack(fill="x", pady=(0, 30))  # Pack divider stretching across card width
        
        # Description
        intro_label = tk.Label(hero_card, text="A premium, live-evaluation simulator designed to help you master Group Discussions. Configure participants, select custom topic categories, track timer durations, grade performance criteria live, and export detailed report cards.", font=("Segoe UI", 12), fg=TEXT_MID, bg=BG_CARD, justify="left", wraplength=550)  # Description text
        intro_label.pack(anchor="w", pady=(0, 40))  # Pack description text
        
        # Start Session Button
        start_btn = make_button(hero_card, "Start Session →", BTN_PRIMARY, lambda: self.show_screen(self.build_setup_screen), width=25)  # Reusable button call
        start_btn.pack(fill="x", pady=(0, 15))  # Pack button to match full card width
        
        # Exit Button
        exit_btn = make_button(hero_card, "Exit Application", BTN_DANGER, self.root.quit, width=25)  # Reusable button call for Exit
        exit_btn.pack(fill="x")  # Pack exit button full width
        
        # Right Sidebar Panel (30%)
        right_panel = tk.Frame(self.container, bg=BG_PRIMARY, padx=16, pady=12)  # Create right sidebar panel frame
        right_panel.grid(row=0, column=1, sticky="nsew")  # Position inside grid layout
        
        # Tips card container (BG_ACCENT1 Lavender)
        tips_border, tips_card = create_card(right_panel, accent_color=BTN_SUCCESS, bg_color=BG_ACCENT1)  # Create lavender card with success accent top strip
        tips_border.pack(fill="both", expand=True, pady=(10, 15))  # Pack tips card
        
        # Tips Title
        tips_title = tk.Label(tips_card, text="💡 GD Tips", font=("Segoe UI", 16, "bold"), fg=TEXT_DARK, bg=BG_ACCENT1)  # Tips section header label
        tips_title.pack(anchor="w", pady=(0, 15))  # Pack tips header label
        
        # Loop through tips list to render rows
        for tip in TIPS_LIST:  # Loop through tips constants list
            row = tk.Frame(tips_card, bg=BG_ACCENT1)  # Create horizontal row frame matching lavender bg
            row.pack(fill="x", pady=4, anchor="w")  # Pack row frame
            
            indicator = tk.Frame(row, bg=BTN_SUCCESS, width=2)  # 2px width indicator frame
            indicator.pack(side="left", fill="y", padx=(0, 10))  # Pack indicator frame on the left edge
            
            tip_lbl = tk.Label(row, text=tip, font=("Segoe UI", 10), fg=TEXT_MID, bg=BG_ACCENT1, justify="left", wraplength=220)  # Tip description label
            tip_lbl.pack(side="left", fill="x", expand=True)  # Pack description label
            
        # Phrase of the Day Card container (BG_ACCENT3 Peach)
        phrase_border, phrase_card = create_card(right_panel, accent_color=GOLD, bg_color=BG_ACCENT3)  # Create peach card with gold top strip
        phrase_border.pack(fill="x", pady=(0, 10))  # Pack phrase of the day card
        
        # Phrase Title
        phrase_title = tk.Label(phrase_card, text="Phrase of the Day", font=("Segoe UI", 11, "bold"), fg=GOLD, bg=BG_ACCENT3)  # Title label styled in gold
        phrase_title.pack(anchor="w", pady=(0, 5))  # Pack title label
        
        # Phrase Text
        random_phrase = random.choice(PHRASE_LIST)  # Pick random phrase from constants list
        phrase_body = tk.Label(phrase_card, text=f'"{random_phrase}"', font=("Segoe UI", 11, "italic"), fg=TEXT_DARK, bg=BG_ACCENT3, justify="left", wraplength=220)  # Phrase text body label
        phrase_body.pack(anchor="w")  # Pack phrase text label
        
        # Bottom Footer strip (Full Width)
        footer = tk.Frame(self.container, bg=BG_ACCENT1, height=45)  # Thin footer frame container in lavender accent
        footer.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(15, 0))  # Position spanning all columns
        
        # Footer Title
        footer_title = tk.Label(footer, text="Supported categories:", font=("Segoe UI", 10, "bold"), fg=TEXT_MID, bg=BG_ACCENT1)  # Footer descriptor label
        footer_title.pack(side="left", padx=15, pady=10)  # Pack descriptor label
        
        # Loop to show category preview tags
        for cat in CATEGORIES:  # Loop through categories tuple
            pill = tk.Frame(footer, bg=BG_CARD, padx=8, pady=2, bd=1, relief="solid", colormap="")  # Outline border pill frame
            pill.config(highlightbackground=BORDER, highlightthickness=1)  # Apply subtle gray border styling
            pill.pack(side="left", padx=5, pady=8)  # Pack pill frame horizontally
            
            pill_lbl = tk.Label(pill, text=cat, font=("Segoe UI", 9, "bold"), fg=BTN_PRIMARY, bg=BG_CARD)  # Category label inside pill
            pill_lbl.pack()  # Pack category text inside pill

    # =====================================================================
    # SCREEN 2: PARTICIPANT SETUP BUILDER
    # =====================================================================
    def build_setup_screen(self):  # Method to construct Participant Setup screen layout
        self.container.grid_columnconfigure(0, weight=3)  # Left panel takes 30% width
        self.container.grid_columnconfigure(1, weight=7)  # Right panel takes 70% width
        self.container.grid_rowconfigure(0, weight=1)  # Expand single row
        
        # Left Panel (30% width) - Instruction Sidebar
        left_panel = tk.Frame(self.container, bg=BG_PRIMARY, padx=16, pady=12)  # Create left frame container
        left_panel.grid(row=0, column=0, sticky="nsew")  # Position inside grid columns
        
        # Sidebar lavender card container
        side_border, side_card = create_card(left_panel, accent_color=BTN_PRIMARY, bg_color=BG_ACCENT1)  # Lavender card with violet top strip
        side_border.pack(fill="both", expand=True)  # Pack card container
        
        # Icon Row
        icon_row = tk.Label(side_card, text="👥  🎯  📋", font=("Segoe UI", 24), fg=BTN_PRIMARY, bg=BG_ACCENT1)  # Unicode icons label
        icon_row.pack(anchor="w", pady=(10, 20))  # Pack icons label
        
        # Step indicator label
        step_lbl = tk.Label(side_card, text="Step 1 of 3\nSetup Participants", font=("Segoe UI", 14, "bold"), fg=TEXT_DARK, bg=BG_ACCENT1, justify="left")  # Step header
        step_lbl.pack(anchor="w", pady=(0, 20))  # Pack step header label
        
        # Instructions paragraph
        inst_lbl = tk.Label(side_card, text="Please specify the number of speakers participating in this session. Once selected, input their individual names. Finally, choose the desired speaking order before proceeding to the topic selector.", font=("Segoe UI", 11), fg=TEXT_MID, bg=BG_ACCENT1, justify="left", wraplength=220)  # Instruction paragraph text label
        inst_lbl.pack(anchor="w")  # Pack instruction paragraph label
        
        # Right Panel (70% width) - Main Setup Inputs Area
        right_panel = tk.Frame(self.container, bg=BG_PRIMARY, padx=16, pady=12)  # Create right frame container matching primary bg
        right_panel.grid(row=0, column=1, sticky="nsew")  # Position inside grid columns
        
        # Card 1: Count Selection Card
        count_border, count_card = create_card(right_panel, accent_color=BTN_PRIMARY)  # White card with violet top strip
        count_border.pack(fill="x", pady=(0, 15))  # Pack count card
        
        count_lbl = tk.Label(count_card, text="Number of Participants", font=("Segoe UI", 13, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Header label
        count_lbl.pack(anchor="w", pady=(0, 10))  # Pack header label
        
        count_row = tk.Frame(count_card, bg=BG_CARD)  # Row frame containing spinbox and confirmation button
        count_row.pack(fill="x")  # Pack row frame
        
        # Styled Spinbox (Values 1-10)
        self.setup_spinbox = tk.Spinbox(count_row, from_=1, to=10, font=("Segoe UI", 11), width=8, bg=BG_CARD, fg=TEXT_DARK, relief="solid", bd=1, justify="center")  # Spinbox widget
        self.setup_spinbox.pack(side="left", padx=(0, 20), ipady=5)  # Pack spinbox with internal vertical padding
        
        # Add Names button
        add_names_btn = make_button(count_row, "Add Names →", BTN_PRIMARY, self.setup_name_fields, width=15)  # Generate inputs call
        add_names_btn.pack(side="left")  # Pack confirm button
        
        # Card 2: Dynamic Name Fields Scrollable Container Card
        self.names_border, self.names_card = create_card(right_panel, accent_color=BTN_SUCCESS)  # White card with success green top strip
        
        # Container to hold dynamic entries Canvas
        self.entries_scroll_container = tk.Frame(self.names_card, bg=BG_CARD)  # Entries wrapper frame
        self.entries_scroll_container.pack(fill="both", expand=True)  # Pack entries wrapper frame
        
        # List tracking active name entries
        self.setup_name_entries = []  # Initialize empty tracking list
        
        # Card 3: Speaking Order selection frame container card
        order_border, order_card = create_card(right_panel, accent_color=GOLD)  # White card with gold top strip
        order_border.pack(fill="x", pady=(15, 15))  # Pack speaking order card
        
        order_lbl = tk.Label(order_card, text="Speaking Order Selection", font=("Segoe UI", 13, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Card label
        order_lbl.pack(anchor="w", pady=(0, 15))  # Pack card label
        
        options_row = tk.Frame(order_card, bg=BG_CARD)  # Row container for cards
        options_row.pack(fill="x")  # Pack row container
        
        # Custom Toggle-Card Option 1 (Sequential)
        self.card_seq = tk.Frame(options_row, bg=BG_CARD, bd=1, relief="solid", padx=15, pady=10)  # Frame representing sequential card
        self.card_seq.pack(side="left", fill="x", expand=True, padx=(0, 10))  # Pack card
        self.dot_seq = tk.Label(self.card_seq, text="●", font=("Segoe UI", 12, "bold"), fg=BTN_PRIMARY, bg=BG_CARD)  # Highlighted dot symbol
        self.dot_seq.pack(side="left", padx=(0, 10))  # Pack dot on left
        lbl_seq = tk.Label(self.card_seq, text="Sequential (As Entered)", font=("Segoe UI", 11, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Label widget
        lbl_seq.pack(side="left")  # Pack label
        
        # Custom Toggle-Card Option 2 (Random)
        self.card_rand = tk.Frame(options_row, bg=BG_CARD, bd=1, relief="solid", padx=15, pady=10)  # Frame representing random card
        self.card_rand.pack(side="left", fill="x", expand=True, padx=(10, 0))  # Pack card
        self.dot_rand = tk.Label(self.card_rand, text="○", font=("Segoe UI", 12, "bold"), fg=TEXT_LIGHT, bg=BG_CARD)  # Muted dot symbol
        self.dot_rand.pack(side="left", padx=(0, 10))  # Pack dot on left
        lbl_rand = tk.Label(self.card_rand, text="Random (Shuffled)", font=("Segoe UI", 11, "bold"), fg=TEXT_MID, bg=BG_CARD)  # Label widget
        lbl_rand.pack(side="left")  # Pack label
        
        # Mouse click bindings for custom toggle cards
        def select_seq(e):  # Event callback to select sequential speaking order
            self.order_var.set("Sequential")  # Update string variable value
            self.update_order_toggles()  # Call visual update function
        def select_rand(e):  # Event callback to select randomized speaking order
            self.order_var.set("Random")  # Update string variable value
            self.update_order_toggles()  # Call visual update function
            
        self.card_seq.bind("<Button-1>", select_seq)  # Bind click event on sequential frame
        self.dot_seq.bind("<Button-1>", select_seq)  # Bind click event on dot label
        lbl_seq.bind("<Button-1>", select_seq)  # Bind click event on description label
        
        self.card_rand.bind("<Button-1>", select_rand)  # Bind click event on random frame
        self.dot_rand.bind("<Button-1>", select_rand)  # Bind click event on dot label
        lbl_rand.bind("<Button-1>", select_rand)  # Bind click event on description label
        
        # Initialize default visual toggle highlights
        self.update_order_toggles()  # Apply default highlights
        
        # Continue Navigation Button
        continue_btn = make_button(right_panel, "Continue to Topic Selection →", BTN_SUCCESS, self.validate_setup_and_continue, width=30)  # Reusable button call
        continue_btn.pack(fill="x", side="bottom")  # Pack continue button full width at the bottom
        
        # Draw dynamic name inputs by default
        self.setup_name_fields()  # Load default entries row

    # =====================================================================
    # SETUP HELPER: RENDER TOGGLED HIGHLIGHTS
    # =====================================================================
    def update_order_toggles(self):  # Method to toggle custom radio borders
        if self.order_var.get() == "Sequential":  # Check if sequential order is active selection
            self.card_seq.config(highlightbackground=BTN_PRIMARY, highlightthickness=2, highlightcolor=BTN_PRIMARY)  # Highlight border primary color
            self.dot_seq.config(text="●", fg=BTN_PRIMARY)  # Draw colored bullet symbol
            self.card_rand.config(highlightbackground=BORDER, highlightthickness=1, highlightcolor=BORDER)  # Mute border color
            self.dot_rand.config(text="○", fg=TEXT_LIGHT)  # Draw empty bullet symbol
        else:  # If random order is active selection
            self.card_rand.config(highlightbackground=BTN_PRIMARY, highlightthickness=2, highlightcolor=BTN_PRIMARY)  # Highlight border primary color
            self.dot_rand.config(text="●", fg=BTN_PRIMARY)  # Draw colored bullet symbol
            self.card_seq.config(highlightbackground=BORDER, highlightthickness=1, highlightcolor=BORDER)  # Mute border color
            self.dot_seq.config(text="○", fg=TEXT_LIGHT)  # Draw empty bullet symbol

    # =====================================================================
    # SETUP HELPER: DYNAMIC FIELDS DRAW LOOP
    # =====================================================================
    def setup_name_fields(self):  # Method to dynamically compile name entries inside Canvas
        for widget in self.entries_scroll_container.winfo_children():  # Loop through current subwidgets
            widget.destroy()  # Delete widgets to rebuild frame
            
        self.setup_name_entries.clear()  # Clear entry tracking list
        
        try:  # Guard against conversion exceptions
            count = int(self.setup_spinbox.get())  # Convert spinbox value string to integer
        except ValueError:  # Exception fallback
            count = 3  # Set count to 3 by default
            
        self.names_border.pack(fill="both", expand=True, pady=(0, 15))  # Re-pack dynamic entries card wrapper frame
        
        # Scrollable Canvas setup for entry widgets
        canvas = tk.Canvas(self.entries_scroll_container, bg=BG_CARD, highlightthickness=0, height=180)  # Create canvas widget
        scrollbar = tk.Scrollbar(self.entries_scroll_container, orient="vertical", command=canvas.yview)  # Scrollbar widget
        scroll_frame = tk.Frame(canvas, bg=BG_CARD)  # Inside frame housed by Canvas window
        
        # Configure canvas scrolling callback
        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))  # Update scroll region size
        canvas_window = canvas.create_window((0, 0), window=scroll_frame, anchor="nw")  # Create container window inside canvas and keep window ID reference
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(canvas_window, width=e.width))  # Bind configure event to stretch inner frame to outer canvas width
        canvas.configure(yscrollcommand=scrollbar.set)  # Hook scrollbar callback
        
        canvas.pack(side="left", fill="both", expand=True)  # Pack canvas on left
        scrollbar.pack(side="right", fill="y")  # Pack scrollbar on right
        
        for i in range(count):  # Loop through active count limit
            row_frame = tk.Frame(scroll_frame, bg=BG_CARD, pady=5)  # Horizontal entry row frame
            row_frame.pack(fill="x", expand=True, anchor="w")  # Pack row frame stretching across
            
            num_lbl = tk.Label(row_frame, text=f"{i+1}.", font=("Segoe UI", 11, "bold"), fg=TEXT_DARK, bg=BG_CARD, width=3, anchor="e")  # Numbering label
            num_lbl.pack(side="left", padx=(0, 10))  # Pack numbering label
            
            icon_lbl = tk.Label(row_frame, text="👤", font=("Segoe UI", 12), fg=TEXT_MID, bg=BG_CARD)  # Icon label
            icon_lbl.pack(side="left", padx=(0, 10))  # Pack icon label
            
            # Bottom border wrapper frame
            border_wrapper = tk.Frame(row_frame, bg=BORDER, height=26)  # Frame container acting as entry bottom border line
            border_wrapper.pack(side="left", fill="x", expand=True, padx=(0, 15))  # Pack border container
            border_wrapper.pack_propagate(False)  # Lock height to match border line thickness
            
            entry = tk.Entry(border_wrapper, bg=BG_PRIMARY, fg=TEXT_DARK, bd=0, font=("Segoe UI", 11))  # Entry widget with flat background matching BG_PRIMARY
            entry.pack(fill="both", expand=True, pady=(0, 1))  # Pack Entry leaving bottom 1px for border line
            
            # Prepopulate with fallback name safely
            name_val = f"Person {i+1}"  # Prepopulate with generic Person X name instead of specific names
            entry.insert(0, name_val)  # Set text value
            
            self.setup_name_entries.append(entry)  # Store reference in tracking list

    # =====================================================================
    # SETUP HELPER: VALUE VALIDATIONS
    # =====================================================================
    def validate_setup_and_continue(self):  # Method to perform validations and save names
        self.participant_names.clear()  # Empty current names tracker list
        
        for i, entry in enumerate(self.setup_name_entries):  # Loop through all text entry fields
            name = entry.get().strip()  # Retrieve text and strip whitespace
            if not name:  # Check if field was left blank
                name = f"Person {i+1}"  # Fallback to Person X if left blank
            if name in self.participant_names:  # Check for duplicate names
                messagebox.showerror("Input Error", f"Duplicate name detected: '{name}'. Please use unique names!")  # Show alert dialog
                return  # Block navigation
            self.participant_names.append(name)  # Add name to names tracking list
            
        # Determine speaking turn order sequence
        if self.order_var.get() == "Random":  # Check if random order was selected
            self.turn_order = list(self.participant_names)  # Create a copy of participant list
            random.shuffle(self.turn_order)  # Shuffle names copy randomly
        else:  # If sequential order is selected
            self.turn_order = list(self.participant_names)  # Use list in original entered sequence
            
        # Navigate to Topic Selection screen
        self.show_screen(self.build_topic_screen)  # Switch screen

    # =====================================================================
    # SCREEN 3: TOPIC SELECTION SCREEN BUILDER
    # =====================================================================
    def build_topic_screen(self):  # Method to construct Topic Selection screen layout
        self.container.grid_columnconfigure(0, weight=3)  # Configure column 0 to take 30% width
        self.container.grid_columnconfigure(1, weight=7)  # Configure column 1 to take 70% width
        self.container.grid_rowconfigure(0, weight=1)  # Expand single row
        
        # Left Panel (30% width) - Topic Category Sidebar
        left_panel = tk.Frame(self.container, bg=BG_PRIMARY, padx=16, pady=12)  # Create left frame container
        left_panel.grid(row=0, column=0, sticky="nsew")  # Position inside grid columns
        
        # Mint Wash sidebar card container
        side_border, side_card = create_card(left_panel, accent_color=BTN_PRIMARY, bg_color=BG_ACCENT2)  # Mint card with violet top strip
        side_border.pack(fill="both", expand=True)  # Pack sidebar card
        
        # Card title
        side_title = tk.Label(side_card, text="Topic Category", font=("Segoe UI", 14, "bold"), fg=TEXT_DARK, bg=BG_ACCENT2)  # Header label widget
        side_title.pack(anchor="w", pady=(5, 20))  # Pack header label widget
        
        # List of Category item frames tracking dictionary
        self.cat_item_frames = {}  # Clean and initialize frame trackers
        
        # Category items list builder
        # Scrollable canvas for category list
        cat_canvas = tk.Canvas(side_card, bg=BG_ACCENT2, highlightthickness=0)
        cat_scrollbar = tk.Scrollbar(side_card, orient="vertical", command=cat_canvas.yview)
        cat_scroll_frame = tk.Frame(cat_canvas, bg=BG_ACCENT2)

        cat_scroll_frame.bind("<Configure>", lambda e: cat_canvas.configure(scrollregion=cat_canvas.bbox("all")))
        cat_canvas.create_window((0, 0), window=cat_scroll_frame, anchor="nw")
        cat_canvas.configure(yscrollcommand=cat_scrollbar.set)

        cat_canvas.pack(side="left", fill="both", expand=True)
        cat_scrollbar.pack(side="right", fill="y")

        self.cat_item_frames = {}

        for cat in CATEGORIES:
            is_selected = (cat == self.selected_category)
            bg_val = BTN_PRIMARY if is_selected else BG_ACCENT2
            fg_val = "#FFFFFF" if is_selected else TEXT_DARK

            cat_row = tk.Frame(cat_scroll_frame, bg=bg_val, padx=12, pady=8, bd=1, relief="flat")
            cat_row.pack(fill="x", pady=4, anchor="w")

            cat_lbl = tk.Label(cat_row, text=cat, font=("Segoe UI", 11, "bold"), fg=fg_val, bg=bg_val)
            cat_lbl.pack(side="left")

            self.cat_item_frames[cat] = (cat_row, cat_lbl)

            def make_click_handler(c=cat):
                return lambda e: self.select_category_from_sidebar(c)

            cat_row.bind("<Button-1>", make_click_handler())
            cat_lbl.bind("<Button-1>", make_click_handler())
            
        # Right Panel (70% width) - Topic Selector Area
        right_panel = tk.Frame(self.container, bg=BG_PRIMARY, padx=16, pady=12)  # Create right frame matching primary bg
        right_panel.grid(row=0, column=1, sticky="nsew")  # Position inside grid columns
        
        # Card 1: Category Selection Combobox
        cb_border, cb_card = create_card(right_panel, accent_color=BTN_PRIMARY)  # White card with violet top strip
        cb_border.pack(fill="x", pady=(0, 15))  # Pack card
        
        cb_lbl = tk.Label(cb_card, text="Choose Category Dropdown", font=("Segoe UI", 12, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Heading
        cb_lbl.pack(anchor="w", pady=(0, 10))  # Pack heading
        
        self.topic_combobox = ttk.Combobox(cb_card, values=list(CATEGORIES), state="readonly", font=("Segoe UI", 11))  # Combobox widget
        self.topic_combobox.set(self.selected_category)  # Match combobox with state variable
        self.topic_combobox.pack(fill="x")  # Pack combobox full width
        self.topic_combobox.bind("<<ComboboxSelected>>", self.on_combobox_category_changed)  # Bind change event
        
        # Card 2: Topics Listbox card
        list_border, list_card = create_card(right_panel, accent_color=BTN_PRIMARY)  # White card with violet top strip
        list_border.pack(fill="both", expand=True, pady=(0, 15))  # Pack list card
        
        list_lbl = tk.Label(list_card, text="Available Topics List", font=("Segoe UI", 12, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Heading
        list_lbl.pack(anchor="w", pady=(0, 10))  # Pack heading
        
        # Listbox scroll container frame
        list_scroll = tk.Frame(list_card, bg=BG_CARD)  # Scroll wrapper
        list_scroll.pack(fill="both", expand=True)  # Pack scroll wrapper
        
        scrollbar = tk.Scrollbar(list_scroll, orient="vertical")  # Create vertical scrollbar
        
        # Styled listbox matching details
        self.topic_listbox = tk.Listbox(list_scroll, yscrollcommand=scrollbar.set, font=("Segoe UI", 11), fg=TEXT_DARK, bg=BG_CARD, relief="flat", bd=0, highlightthickness=0, selectbackground=BG_ACCENT1, selectforeground=BTN_PRIMARY)  # Listbox widget
        self.topic_listbox.pack(side="left", fill="both", expand=True)  # Pack listbox on left
        
        scrollbar.config(command=self.topic_listbox.yview)  # Hook scrollbar to listbox vertical scrolling
        scrollbar.pack(side="right", fill="y")  # Pack scrollbar on right
        self.topic_listbox.bind("<<ListboxSelect>>", self.on_topic_list_selected)  # Bind select event
        
        # Card 3: Active Topic showcase display peach card (BG_ACCENT3)
        show_border, show_card = create_card(right_panel, accent_color=GOLD, bg_color=BG_ACCENT3)  # Peach card with gold top strip
        show_border.pack(fill="x", pady=(0, 15))  # Pack card
        
        show_title = tk.Label(show_card, text="Selected Discussion Topic Preview", font=("Segoe UI", 11, "bold"), fg=GOLD, bg=BG_ACCENT3)  # Gold title label
        show_title.pack(anchor="w", pady=(0, 5))  # Pack gold title label
        
        self.active_topic_lbl = tk.Label(show_card, text="No topic selected yet. Use the menus above or generate a random topic.", font=("Segoe UI", 13, "bold"), fg=TEXT_DARK, bg=BG_ACCENT3, justify="left", wraplength=550)  # Large preview text label
        self.active_topic_lbl.pack(anchor="w")  # Pack preview text label
        
        # Button Row Container
        btn_row = tk.Frame(right_panel, bg=BG_PRIMARY)  # Row frame matching primary background
        btn_row.pack(fill="x")  # Pack row frame
        
        # Random Topic Button
        rand_btn = make_button(btn_row, "🎲 Random Topic", BTN_NEUTRAL, self.generate_random_topic, width=15)  # Reusable neutral button call
        rand_btn.pack(side="left", padx=(0, 15))  # Pack button on left
        
        # Start Discussion Button
        start_btn = make_button(btn_row, "Start Discussion →", BTN_PRIMARY, self.start_discussion_session, width=25)  # Reusable primary button call
        start_btn.pack(side="right")  # Pack button on right
        
        # Render initial listbox topics
        self.load_category_topics()  # Load default list items

    # =====================================================================
    # TOPIC SELECTION HELPER: SIDEBAR SELECTOR
    # =====================================================================
    def select_category_from_sidebar(self, category):  # Method to handle clicking category on sidebar
        self.selected_category = category  # Update selected category string in state variables
        self.topic_combobox.set(category)  # Update combobox dropdown selection text
        
        # Update sidebar visual highlights
        for cat, widgets in self.cat_item_frames.items():  # Iterate through category rows
            frame, lbl = widgets  # Unpack row frame and label widgets
            if cat == category:  # Highlight active category row
                frame.config(bg=BTN_PRIMARY)  # Violet background color
                lbl.config(bg=BTN_PRIMARY, fg="#FFFFFF")  # White text color
            else:  # Reset inactive category rows
                frame.config(bg=BG_ACCENT2)  # Mint background color
                lbl.config(bg=BG_ACCENT2, fg=TEXT_DARK)  # Charcoal text color
                
        self.load_category_topics()  # Reload listbox entries

    # =====================================================================
    # TOPIC SELECTION HELPER: COMBOBOX CHANGE HANDLER
    # =====================================================================
    def on_combobox_category_changed(self, event):  # Event callback for combobox category selection
        category = self.topic_combobox.get()  # Fetch selection string
        self.select_category_from_sidebar(category)  # Delegate task to sidebar highlight handler

    # =====================================================================
    # TOPIC SELECTION HELPER: LISTBOX DATA LOADER
    # =====================================================================
    def load_category_topics(self):  # Method to load topics corresponding to active category selection
        self.topic_listbox.delete(0, tk.END)  # Remove all items from listbox
        topics = TOPICS_DICT.get(self.selected_category, [])  # Fetch topics array from dictionary
        
        for topic in topics:  # Loop through topics array
            self.topic_listbox.insert(tk.END, topic)  # Insert topic at end index
            
        if topics:  # Check if topics exist
            self.topic_listbox.selection_set(0)  # Select first item in listbox by default
            self.on_topic_list_selected(None)  # Call item selected callback

    # =====================================================================
    # TOPIC SELECTION HELPER: ITEM SELECTION CALLBACK
    # =====================================================================
    def on_topic_list_selected(self, event):  # Method to update preview text card on listbox item selection
        selected_indices = self.topic_listbox.curselection()  # Read selected index tuple
        if selected_indices:  # If select tuple is populated
            index = selected_indices[0]  # Get index integer
            topic = self.topic_listbox.get(index)  # Read item string value from listbox
            self.selected_topic = topic  # Update selected topic variable
            self.active_topic_lbl.config(text=topic)  # Update preview label text widget

    # =====================================================================
    # TOPIC SELECTION HELPER: RANDOM TOPIC GENERATION
    # =====================================================================
    def generate_random_topic(self):  # Method to select random category and topic
        random_cat = random.choice(CATEGORIES)  # Choose category string randomly
        self.select_category_from_sidebar(random_cat)  # Set active category and updates sidebar highlights
        
        topics = TOPICS_DICT.get(random_cat, [])  # Fetch topics array corresponding to category
        if topics:  # Check if topics exist
            random_idx = random.randint(0, len(topics) - 1)  # Choose a random index integer
            self.topic_listbox.selection_clear(0, tk.END)  # Clear current selections
            self.topic_listbox.selection_set(random_idx)  # Set random topic selected
            self.on_topic_list_selected(None)  # Update preview label text widget

    # =====================================================================
    # TOPIC SELECTION HELPER: DISCUSSION INITIALIZER
    # =====================================================================
    def start_discussion_session(self):  # Method to initialize simulator and switch screens
        if not self.selected_topic or "No topic selected" in self.selected_topic:  # Check if topic is invalid
            messagebox.showerror("Selection Error", "Please select a topic before starting the session!")  # Show error popup
            return  # Block navigation
            
        self.participant_responses.clear()  # Clear previous response texts tracking dictionary
        self.participant_scores.clear()  # Clear previous scores tracking dictionary
        self.current_speaker_index = 0  # Reset current turn index counter back to 0
        
        for name in self.participant_names:  # Iterate over participant names list
            self.participant_scores[name] = {crit: 3 for crit in CRITERIA}  # Set starting criteria score value to 3
            self.participant_responses[name] = ""  # Set empty starting response note text
            
        self.session_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Capture date and time stamp
        self.timer_seconds = 60  # Set turn duration limit to 60 seconds
        self.timer_active = False  # Start timer in paused state initially until manual start click
        
        self.show_screen(self.build_discussion_screen)  # Navigate to Discussion Screen page

    # =====================================================================
    # SCREEN 4: DISCUSSION ARENA BUILDER (LIVE SIMULATOR)
    # =====================================================================
    def build_discussion_screen(self):  # Method to construct live Discussion Arena dashboard
        current_speaker = self.turn_order[self.current_speaker_index]  # Fetch active speaker name string
        
        # Grid layout division (Full-Width Header, split sidebar panels below)
        self.container.grid_columnconfigure(0, weight=35)  # Left panel column takes 35% width
        self.container.grid_columnconfigure(1, weight=65)  # Right panel column takes 65% width
        self.container.grid_rowconfigure(0, weight=1)  # Header row 0
        self.container.grid_rowconfigure(1, weight=9)  # Content row 1
        
        # Full-width Top Bar Header Panel (Row 0)
        top_bar = tk.Frame(self.container, bg=BG_ACCENT1, padx=20, pady=10)  # Create header frame container
        top_bar.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 15))  # Position spanning all columns
        
        # Topic Name
        topic_lbl = tk.Label(top_bar, text=f"Topic: {self.selected_topic}", font=("Segoe UI", 12, "bold"), fg=TEXT_DARK, bg=BG_ACCENT1, wraplength=500, justify="left")  # Topic name label
        topic_lbl.pack(side="left", anchor="w")  # Pack topic label on left
        
        # Timer box container
        timer_box = tk.Frame(top_bar, bg=BG_CARD, padx=12, pady=4, bd=1, relief="solid")  # Frame styled as border card
        timer_box.config(highlightbackground=BORDER, highlightthickness=1)  # Set subtle border
        timer_box.pack(side="right", padx=10)  # Pack timer box on right
        
        self.timer_lbl = tk.Label(timer_box, text=f"{self.timer_seconds}s", font=("Segoe UI", 24, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Countdown text label widget
        self.timer_lbl.pack()  # Pack countdown label
        
        # Timer start/pause toggle button
        btn_text = "⏸ Pause" if self.timer_active else "▶ Start"  # Toggle label depending on status
        btn_color = BTN_NEUTRAL if self.timer_active else BTN_SUCCESS  # Toggle background color depending on status
        self.timer_toggle_btn = make_button(top_bar, btn_text, btn_color, self.toggle_timer_action, width=8)  # Reusable button call for play/pause control
        self.timer_toggle_btn.pack(side="right", padx=10)  # Pack toggle button next to timer box
        
        # Turn badge container
        turn_badge = tk.Frame(top_bar, bg=BTN_PRIMARY, padx=10, pady=4)  # Create colored frame container
        turn_badge.pack(side="right", padx=15)  # Pack turn badge container next to timer
        
        turn_lbl = tk.Label(turn_badge, text=f"Turn {self.current_speaker_index + 1} of {len(self.turn_order)}", font=("Segoe UI", 11, "bold"), fg="#FFFFFF", bg=BTN_PRIMARY)  # Turn index text label widget
        turn_lbl.pack()  # Pack turn text label widget
        
        # Left Sidebar Panel (35% width, Row 1)
        left_panel = tk.Frame(self.container, bg=BG_PRIMARY, padx=16, pady=12)  # Create left frame container
        left_panel.grid(row=1, column=0, sticky="nsew")  # Position inside grid columns
        
        # Left card 1: Current Speaker details card
        self.speaker_card_border, self.speaker_card = create_card(left_panel, accent_color=BTN_SUCCESS)  # White card with green top strip
        self.speaker_card_border.pack(fill="x", pady=(0, 15))  # Pack speaker card wrapper frame
        
        # Avatar label
        self.speaker_avatar = tk.Label(self.speaker_card, text="🎤", font=("Segoe UI", 36), fg=BTN_PRIMARY, bg=BG_CARD)  # Icon label widget
        self.speaker_avatar.pack(pady=(0, 10))  # Pack icon label
        
        # Speaker name label
        self.speaker_name_lbl = tk.Label(self.speaker_card, text=current_speaker, font=("Segoe UI", 18, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Speaker name label widget
        self.speaker_name_lbl.pack(pady=2)  # Pack speaker name label widget
        
        # Speaking now sub-label
        self.speaker_title_lbl = tk.Label(self.speaker_card, text="Speaking now...", font=("Segoe UI", 11, "bold"), fg=BTN_SUCCESS, bg=BG_CARD)  # Label widget
        self.speaker_title_lbl.pack(pady=(0, 10))  # Pack sublabel
        
        # Left card 2: Turn Order list card
        order_border, order_card = create_card(left_panel, accent_color=BTN_PRIMARY)  # White card with violet top strip
        order_border.pack(fill="both", expand=True, pady=(0, 15))  # Pack turn order card
        
        order_title = tk.Label(order_card, text="Turn Order Sequence", font=("Segoe UI", 12, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Section label
        order_title.pack(anchor="w", pady=(0, 10))  # Pack section label
        
        # Speakers queue renderer loop
        for idx, speaker in enumerate(self.turn_order):  # Loop through turn order sequence names list
            # Set highlight colors depending on turn position
            if idx == self.current_speaker_index:  # Active speaker
                bg_val = BTN_PRIMARY  # Violet background
                fg_val = "#FFFFFF"  # White text
            elif idx < self.current_speaker_index:  # Completed speaker
                bg_val = BG_ACCENT2  # Mint wash background
                fg_val = TEXT_MID  # Charcoal text
            else:  # Upcoming speaker
                bg_val = BG_CARD  # White background
                fg_val = TEXT_LIGHT  # Muted soft gray text
                
            item_row = tk.Frame(order_card, bg=bg_val, padx=10, pady=6, bd=1, relief="solid")  # Speaker item frame
            item_row.config(highlightbackground=BORDER, highlightthickness=1)  # Set gray outline border
            item_row.pack(fill="x", pady=3)  # Pack item frame
            
            speaker_lbl = tk.Label(item_row, text=f"{idx+1}. {speaker}", font=("Segoe UI", 10, "bold"), fg=fg_val, bg=bg_val)  # Speaker turn index and name label widget
            speaker_lbl.pack(side="left")  # Pack label
            
            if idx < self.current_speaker_index:  # If speaker has spoken, show completed checkmark
                check_lbl = tk.Label(item_row, text="✔", font=("Segoe UI", 10, "bold"), fg=BTN_SUCCESS, bg=bg_val)  # Green checkmark
                check_lbl.pack(side="right")  # Pack checkmark
                
        # Reminders row container (Pills)
        rem_panel = tk.Frame(left_panel, bg=BG_PRIMARY)  # Create frame container
        rem_panel.pack(fill="x")  # Pack frame container
        
        pills_data = [("Be clear", BG_ACCENT1, BTN_PRIMARY), ("Stay relevant", BG_ACCENT2, BTN_SUCCESS), ("Respect others", BG_ACCENT3, GOLD)]  # Custom color data definitions
        for text, bg_c, fg_c in pills_data:  # Loop through data tuples
            pill = tk.Frame(rem_panel, bg=bg_c, padx=8, pady=3, bd=1, relief="solid")  # Pill frame
            pill.config(highlightbackground=BORDER, highlightthickness=1)  # Apply outline border
            pill.pack(side="left", padx=4, expand=True, fill="x")  # Pack pill frame
            pill_lbl = tk.Label(pill, text=text, font=("Segoe UI", 8, "bold"), fg=fg_c, bg=bg_c)  # Text inside pill
            pill_lbl.pack()  # Pack text
            
        # Right Panel (65% width, Row 1) - Note Entry and Ratings Sliders
        right_panel = tk.Frame(self.container, bg=BG_PRIMARY, padx=16, pady=12)  # Create right frame container matching primary bg
        right_panel.grid(row=1, column=1, sticky="nsew")  # Position inside grid columns
        
        # Notes Frame Card
        notes_border, notes_card = create_card(right_panel, accent_color=BTN_PRIMARY)  # White card with violet top strip
        notes_border.pack(fill="both", expand=True, pady=(0, 15))  # Pack notes card
        
        notes_lbl = tk.Label(notes_card, text="Share your point (Enter key thoughts below)", font=("Segoe UI", 12, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Header label
        notes_lbl.pack(anchor="w", pady=(0, 8))  # Pack header label
        
        # Text Notes Widget
        self.notes_text_box = tk.Text(notes_card, font=("Segoe UI", 11), fg=TEXT_DARK, bg=BG_PRIMARY, height=6, relief="flat", bd=0, wrap="word")  # Create flat Text widget styled inside card background
        self.notes_text_box.pack(fill="both", expand=True)  # Pack text widget expanding
        self.notes_text_box.insert("1.0", self.participant_responses.get(current_speaker, ""))  # Restore previous notes text if existing
        self.notes_text_box.bind("<KeyRelease>", self.update_character_count)  # Bind key release to character counter updater
        
        # Character count label widget
        self.char_count_lbl = tk.Label(notes_card, text="Characters: 0 | Words: 0", font=("Segoe UI", 10), fg=TEXT_LIGHT, bg=BG_CARD)  # Character count label widget
        self.char_count_lbl.pack(anchor="e", pady=(5, 0))  # Pack character count label widget
        
        # Live Performance Evaluation Sliders Card
        eval_border, eval_card = create_card(right_panel, accent_color=GOLD)  # White card with gold top strip
        eval_border.pack(fill="x", pady=(0, 15))  # Pack evaluation card
        
        eval_title = tk.Label(eval_card, text="Live Grading Sliders (Scale 1-5)", font=("Segoe UI", 12, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Header label
        eval_title.pack(anchor="w", pady=(0, 10))  # Pack header label
        
        # Grid frame to align scales side-by-side
        scales_grid = tk.Frame(eval_card, bg=BG_CARD)  # Grid frame
        scales_grid.pack(fill="x")  # Pack grid frame
        scales_grid.grid_columnconfigure(0, weight=1)  # Column 0 takes equal space
        scales_grid.grid_columnconfigure(1, weight=1)  # Column 1 takes equal space
        
        # Dictionary to track slider scale widget references
        self.arena_grade_sliders = {}  # Clear previous references and initialize empty dictionary
        
        # Generate sliders inside columns grid layout
        for row_idx, crit in enumerate(CRITERIA):  # Loop through criteria constants list
            col_idx = 0 if row_idx < 3 else 1  # Distribute rows into columns 0 and 1
            grid_row = row_idx if row_idx < 3 else row_idx - 3  # Calculate relative row index
            
            crit_row = tk.Frame(scales_grid, bg=BG_CARD, pady=2)  # Container row frame
            crit_row.grid(row=grid_row, column=col_idx, sticky="ew", padx=10)  # Position inside grid
            
            lbl = tk.Label(crit_row, text=crit, font=("Segoe UI", 10, "bold"), fg=TEXT_DARK, bg=BG_CARD, width=12, anchor="w")  # Criteria name label widget
            lbl.pack(side="left")  # Pack criteria name label widget
            
            # Styled horizontal scale slider widget
            slider = tk.Scale(crit_row, from_=1, to_=5, orient="horizontal", resolution=1, font=("Segoe UI", 8), fg=TEXT_DARK, bg=BG_CARD, activebackground=BG_ACCENT2, troughcolor=BG_PRIMARY, highlightthickness=0, bd=0, length=120)  # Flat scale slider widget
            prev_score = self.participant_scores[current_speaker].get(crit, 3)  # Get saved score value or default to 3
            slider.set(prev_score)  # Set active position
            slider.pack(side="left", fill="x", expand=True, padx=(10, 0))  # Pack slider widget stretching horizontally
            
            self.arena_grade_sliders[crit] = slider  # Store slider reference in tracking dictionary
            
        # Action Buttons frame
        actions_row = tk.Frame(right_panel, bg=BG_PRIMARY)  # Row frame matching background color
        actions_row.pack(fill="x")  # Pack row frame
        
        # Skip Turn Button
        skip_btn = make_button(actions_row, "Skip Turn", BTN_NEUTRAL, self.skip_turn_action, width=12)  # Reusable neutral button call
        skip_btn.pack(side="left")  # Pack skip button
        
        # End Discussion Button
        end_btn = make_button(actions_row, "End Session ⏹", BTN_DANGER, self.end_discussion_action, width=15)  # Reusable danger button call
        end_btn.pack(side="left", padx=15)  # Pack end button next to skip button
        
        # Next Speaker/Finish Button
        next_btn_text = "Next Turn →" if self.current_speaker_index < len(self.turn_order) - 1 else "Finish Session 🏁"  # Determine text label dynamically
        next_btn = make_button(actions_row, next_btn_text, BTN_SUCCESS, self.next_turn_action, width=15)  # Reusable success button call
        next_btn.pack(side="right")  # Pack next button on right
        
        # Trigger dynamic details updates
        self.update_character_count(None)  # Perform initial text counter check
        self.flash_speaker_card()  # Perform speaker card entry flash animation
        self.update_countdown_timer()  # Invoke countdown timer loop

    # =====================================================================
    # DISCUSSION HELPER: TEXT CHARACTER & WORD COUNTER
    # =====================================================================
    def update_character_count(self, event):  # Method to refresh note entry text lengths
        text_val = self.notes_text_box.get("1.0", tk.END).strip()  # Read text and strip space
        char_count = len(text_val)  # Count character length
        word_count = len(text_val.split()) if char_count > 0 else 0  # Count space separated words
        self.char_count_lbl.config(text=f"Characters: {char_count} | Words: {word_count}")  # Update counter label text

    # =====================================================================
    # DISCUSSION HELPER: CARD ENTRANCE FLASH ANIMATION
    # =====================================================================
    def flash_speaker_card(self):  # Method to briefly blink active speaker card background
        self.speaker_card.config(bg=BG_ACCENT2)  # Change background to mint wash
        self.speaker_name_lbl.config(bg=BG_ACCENT2)  # Change label background to mint wash
        self.speaker_title_lbl.config(bg=BG_ACCENT2)  # Change label background to mint wash
        self.speaker_avatar.config(bg=BG_ACCENT2)  # Change avatar background to mint wash
        
        def restore_colors():  # Local helper function to restore original white card colors
            self.speaker_card.config(bg=BG_CARD)  # Restore frame background
            self.speaker_name_lbl.config(bg=BG_CARD)  # Restore label background
            self.speaker_title_lbl.config(bg=BG_CARD)  # Restore label background
            self.speaker_avatar.config(bg=BG_CARD)  # Restore avatar background
            
        self.root.after(150, restore_colors)  # Schedule restore function execution in 150ms

    # =====================================================================
    # DISCUSSION HELPER: TIMER RECURSIVE LOOP
    # =====================================================================
    def update_countdown_timer(self):  # Method to run speaker timer countdown
        if self.timer_active and self.timer_seconds > 0:  # Check if timer is running and time remains
            self.timer_seconds -= 1  # Decrement seconds count
            self.timer_lbl.config(text=f"{self.timer_seconds}s")  # Update seconds text label
            
            # Apply interactive visual pulse color indicators
            if self.timer_seconds <= 5:  # Time critically low warning
                self.timer_lbl.config(fg=BTN_DANGER)  # Change countdown digits color to coral red
            elif self.timer_seconds <= 10:  # Time low warning
                self.timer_lbl.config(fg=GOLD)  # Change countdown digits color to gold
            else:  # Normal state
                self.timer_lbl.config(fg=TEXT_DARK)  # Set countdown digits color to dark charcoal
                
            self.timer_job = self.root.after(1000, self.update_countdown_timer)  # Schedule next loop step in 1 second
        elif self.timer_seconds == 0:  # If countdown timer reaches 0
            self.timer_lbl.config(text="Time's Up!", fg=BTN_DANGER)  # Show Time's Up message
            messagebox.showwarning("Time Out", "Speaker turn duration elapsed! Grade performance and proceed.")  # Display warning popup alert

    # =====================================================================
    # DISCUSSION HELPER: TIMER STATE CONTROLS
    # =====================================================================
    def toggle_timer_action(self):  # Method to toggle timer play/pause state
        if self.timer_active:  # If the timer is currently running
            self.timer_active = False  # Pause the timer
            self.timer_toggle_btn.config(text="▶ Start", bg=BTN_SUCCESS)  # Update button label and color to start state
        else:  # If the timer is currently paused
            self.timer_active = True  # Resume/start the timer
            self.timer_toggle_btn.config(text="⏸ Pause", bg=BTN_NEUTRAL)  # Update button label and color to pause state
            self.update_countdown_timer()  # Restart the countdown recursive loop

    def pause_timer(self):  # Method to pause the countdown timer loop
        self.timer_active = False  # Set timer active flag status to False
        if hasattr(self, 'timer_toggle_btn'):  # Check if button is initialized
            self.timer_toggle_btn.config(text="▶ Start", bg=BTN_SUCCESS)  # Sync toggle button to start state

    def resume_timer(self):  # Method to resume the paused countdown timer loop
        if not self.timer_active and self.timer_seconds > 0:  # Check if timer was paused and has remaining seconds
            self.timer_active = True  # Set timer active flag status to True
            if hasattr(self, 'timer_toggle_btn'):  # Check if button is initialized
                self.timer_toggle_btn.config(text="⏸ Pause", bg=BTN_NEUTRAL)  # Sync toggle button to pause state
            self.update_countdown_timer()  # Call the countdown timer loop method

    # =====================================================================
    # DISCUSSION HELPER: COMMIT DATA
    # =====================================================================
    def save_active_speaker_data(self):  # Method to write notes and grades for current speaker to state variables
        current_speaker = self.turn_order[self.current_speaker_index]  # Fetch speaker name string
        
        # Save key notes text
        notes = self.notes_text_box.get("1.0", tk.END).strip()  # Read text widget contents and strip whitespace
        self.participant_responses[current_speaker] = notes  # Save string value in responses dictionary
        
        # Save scores from sliders
        for crit, slider in self.arena_grade_sliders.items():  # Iterate through sliders dictionary
            self.participant_scores[current_speaker][crit] = int(slider.get())  # Save integer rating in scores dictionary

    # =====================================================================
    # DISCUSSION HELPER: TURNS CONTROLLER
    # =====================================================================
    def next_turn_action(self):  # Method to proceed to the next participant's speaking turn
        self.save_active_speaker_data()  # Save data before switching
        
        if self.timer_job:  # Check if there is an active timer countdown job
            self.root.after_cancel(self.timer_job)  # Cancel timer countdown job execution
            self.timer_job = None  # Reset timer job reference
            
        if self.current_speaker_index < len(self.turn_order) - 1:  # Check if there are remaining speakers in list
            self.current_speaker_index += 1  # Increment current speaker index count
            self.timer_seconds = 60  # Reset countdown seconds back to 60
            self.timer_active = False  # Keep timer in paused state initially for the next speaker until manual start click
            self.show_screen(self.build_discussion_screen)  # Rebuild discussion screen layout for new speaker
        else:  # If final speaker completed their turn
            self.end_discussion_action()  # Call end discussion method to finalize session

    # =====================================================================
    # DISCUSSION HELPER: SKIP SPEAKER TURN
    # =====================================================================
    def skip_turn_action(self):  # Method to skip the current turn without committing performance data
        if self.timer_job:  # Check if there is an active timer callback job
            self.root.after_cancel(self.timer_job)  # Cancel timer callback job execution
            self.timer_job = None  # Reset timer job reference
            
        if self.current_speaker_index < len(self.turn_order) - 1:  # Check if subsequent speakers exist
            self.current_speaker_index += 1  # Increment current speaker index count
            self.timer_seconds = 60  # Reset countdown seconds to 60
            self.timer_active = False  # Keep timer in paused state initially for the next speaker until manual start click
            self.show_screen(self.build_discussion_screen)  # Rebuild discussion screen layout for new speaker
        else:  # If no other speakers remain
            self.end_discussion_action()  # Call end discussion method to finalize session

    # =====================================================================
    # DISCUSSION HELPER: TERMINATE DISCUSSION
    # =====================================================================
    def end_discussion_action(self):  # Method to finalize discussion run and navigate to Results screen
        if self.current_speaker_index < len(self.turn_order) - 1:  # Check if ended early
            confirm = messagebox.askyesno("Confirm End", "Are you sure you want to end the discussion early?")  # Ask confirmation dialog
            if not confirm:  # If user clicks No
                return  # Block termination, remain on Discussion Screen
                
        self.save_active_speaker_data()  # Save active speaker data before ending
        
        if self.timer_job:  # Check if timer loop is still scheduled
            self.root.after_cancel(self.timer_job)  # Cancel the timer loop callback
            self.timer_job = None  # Reset timer reference
        self.timer_active = False  # Set active state flag to False
        
        self.calculate_results_data()  # Call results data compiler method
        self.show_screen(self.build_results_screen)  # Navigate to Results Screen page

    # =====================================================================
    # RESULTS DATA COMPILER HELPER
    # =====================================================================
    def calculate_results_data(self):  # Method to process totals, rankings, and awards
        totals = {}  # Initialize local dictionary to calculate sums
        for name in self.participant_names:  # Iterate over participant names list
            totals[name] = sum(self.participant_scores[name].values())  # Store sum of performance category ratings
            
        self.ranked_participants = sorted(self.participant_names, key=lambda x: totals[x], reverse=True)  # Sort name strings list descending by scores
        
        best_spk = self.ranked_participants[0]  # First name in sorted list represents top speaker
        
        most_act = self.participant_names[0]  # Initialize most active speaker reference to first list element
        highest_part = -1  # Initialize highest participation comparison counter
        for name in self.participant_names:  # Iterate over participant names list
            part_score = self.participant_scores[name]["Participation"]  # Fetch active participation rating value
            if part_score > highest_part:  # Check if rating value exceeds current maximum
                highest_part = part_score  # Update highest participation counter
                most_act = name  # Set current name as most active speaker reference
            elif part_score == highest_part:  # Resolve ties using total score
                if totals[name] > totals[most_act]:  # If tie breaker has higher total score sum
                    most_act = name  # Set tie breaker name as most active speaker reference
                    
        best_op = self.turn_order[0]  # First speaker in order sequence receives Best Opener award
        
        best_con = self.turn_order[-1]  # Last speaker in order sequence receives Best Conclusion award
        
        self.awards = {  # Map award categories to winner names in instance dictionary
            "best_speaker": best_spk,  # Best Speaker winner
            "most_active": most_act,  # Most Active winner
            "best_opener": best_op,  # Best Opener winner
            "best_conclusion": best_con,  # Best Conclusion winner
            "best_score": totals[best_spk],  # Best score total value
        }  # End of awards mapping dictionary

    # =====================================================================
    # SCREEN 5: RESULTS SCREEN BUILDER
    # =====================================================================
    def build_results_screen(self):  # Method to construct Results screen layout
        # Division: Header banner full width, Split columns grid below
        self.container.grid_columnconfigure(0, weight=5)  # Column 0 takes 50% width
        self.container.grid_columnconfigure(1, weight=5)  # Column 1 takes 50% width
        self.container.grid_rowconfigure(0, weight=1)  # Top banner row 0
        self.container.grid_rowconfigure(1, weight=9)  # Columns content row 1
        
        # Top Banner Strip (BG_ACCENT1 Lavender background, Row 0)
        banner = tk.Frame(self.container, bg=BG_ACCENT1, padx=20, pady=10)  # Banner frame widget
        banner.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 15))  # Position spanning all columns
        
        banner_title = tk.Label(banner, text="🏆 Session Complete!", font=("Segoe UI", 16, "bold"), fg=BTN_PRIMARY, bg=BG_ACCENT1)  # Banner header
        banner_title.pack(anchor="w")  # Pack banner header
        
        banner_info = tk.Label(banner, text=f"Date: {self.session_time}  |  Topic: {self.selected_topic}", font=("Segoe UI", 11), fg=TEXT_MID, bg=BG_ACCENT1)  # Date/topic info details label
        banner_info.pack(anchor="w")  # Pack info details label
        
        # Left Panel (50% width, Row 1) - Leaderboard and Awards Spotlight
        left_panel = tk.Frame(self.container, bg=BG_PRIMARY, padx=16, pady=12)  # Create left frame container
        left_panel.grid(row=1, column=0, sticky="nsew")  # Position inside grid columns
        
        # Card 1: Best Speaker Spotlight peach card (BG_ACCENT3)
        spot_border, spot_card = create_card(left_panel, accent_color=GOLD, bg_color=BG_ACCENT3)  # Peach card with gold top strip
        spot_border.pack(fill="x", pady=(0, 15))  # Pack spotlight card
        
        spot_lbl = tk.Label(spot_card, text="⭐ BEST SPEAKER SPOTLIGHT", font=("Segoe UI", 11, "bold"), fg=GOLD, bg=BG_ACCENT3)  # Section header label widget
        spot_lbl.pack(anchor="center", pady=(0, 5))  # Pack label
        
        winner_lbl = tk.Label(spot_card, text=self.awards["best_speaker"], font=("Segoe UI", 22, "bold"), fg=BTN_PRIMARY, bg=BG_ACCENT3)  # Winner name text label widget
        winner_lbl.pack(anchor="center", pady=2)  # Pack winner name label widget
        
        score_lbl = tk.Label(spot_card, text=f"Total Score achieved: {self.awards['best_score']}/25", font=("Segoe UI", 12, "bold"), fg=TEXT_MID, bg=BG_ACCENT3)  # Score total label widget
        score_lbl.pack(anchor="center")  # Pack score label widget
        
        # Card 2: Leaderboard Table Card
        lead_border, lead_card = create_card(left_panel, accent_color=BTN_PRIMARY)  # White card with violet top strip
        lead_border.pack(fill="both", expand=True, pady=(0, 15))  # Pack leaderboard card
        
        lead_title = tk.Label(lead_card, text="Leaderboard Rankings", font=("Segoe UI", 13, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Header label
        lead_title.pack(anchor="w", pady=(0, 15))  # Pack header label
        
        # Draw Leaderboard rows
        for rank, name in enumerate(self.ranked_participants, start=1):  # Loop through rankings list starting at index 1
            row_border = tk.Frame(lead_card, bg=BORDER, padx=1, pady=1)  # Simulated row card border wrapper
            row_border.pack(fill="x", pady=4)  # Pack border wrapper
            
            row = tk.Frame(row_border, bg=BG_CARD, padx=10, pady=8)  # Row content card frame
            row.pack(fill="x")  # Pack row frame
            
            # Left side gold, silver, bronze rank-border strips
            if rank <= 3:  # Check if rank falls in top 3 positions
                border_color = "#F1C40F" if rank == 1 else ("#BDC3C7" if rank == 2 else "#E67E22")  # Gold, Silver, Bronze color mapping
                left_strip = tk.Frame(row, bg=border_color, width=4)  # 4px colored border strip frame
                left_strip.pack(side="left", fill="y", padx=(0, 10))  # Pack left strip frame
                
            rank_lbl = tk.Label(row, text=f"#{rank}", font=("Segoe UI", 11, "bold"), fg=BTN_PRIMARY, bg=BG_CARD, width=4, anchor="w")  # Rank placement label
            rank_lbl.pack(side="left")  # Pack rank placement label
            
            name_lbl = tk.Label(row, text=name, font=("Segoe UI", 11, "bold"), fg=TEXT_DARK, bg=BG_CARD, width=15, anchor="w")  # Speaker name label
            name_lbl.pack(side="left")  # Pack speaker name label
            
            total_score = sum(self.participant_scores[name].values())  # Calculate sum of scores
            score_val = tk.Label(row, text=f"{total_score}/25", font=("Segoe UI", 11, "bold"), fg=TEXT_MID, bg=BG_CARD, width=6, anchor="e")  # Total score text label
            score_val.pack(side="right", padx=(10, 0))  # Pack score text label
            
            # Mini progress score bar track
            bar_track = tk.Frame(row, bg=BG_PRIMARY, height=10, width=100)  # Outer track frame container
            bar_track.pack_propagate(False)  # Lock dimensions to prevent resizing
            bar_track.pack(side="right")  # Pack outer track frame container
            
            # Inner fill bar frame representing progress
            bar_fill = tk.Frame(bar_track, bg=BTN_SUCCESS, height=10, width=0)  # Set starting width to 0 for growth animation
            bar_fill.pack(side="left")  # Pack fill bar aligned left
            
            # Calculate target width pixels
            target_w = int((total_score / 25.0) * 100)  # Convert rating ratio out of 100 pixels total
            self.animate_progress_bars(bar_fill, target_w)  # Animate width growth
            
        # Right Panel (50% width, Row 1) - Score Breakdown & Special Awards
        right_panel = tk.Frame(self.container, bg=BG_PRIMARY, padx=16, pady=12)  # Create right frame container matching primary bg
        right_panel.grid(row=1, column=1, sticky="nsew")  # Position inside grid columns
        
        # Card 1: Score Breakdown container Card
        break_border, break_card = create_card(right_panel, accent_color=BTN_PRIMARY)  # White card with violet top strip
        break_border.pack(fill="both", expand=True, pady=(0, 15))  # Pack card
        
        break_lbl = tk.Label(break_card, text="Detailed Participant Score Breakdown", font=("Segoe UI", 13, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Header label
        break_lbl.pack(anchor="w", pady=(0, 10))  # Pack header label
        
        # Dynamic scrollable container for breakdown collapsible items
        scroll_container = tk.Frame(break_card, bg=BG_CARD)  # Scroll frame container wrapper
        scroll_container.pack(fill="both", expand=True)  # Pack scroll frame container wrapper
        
        canvas_break = tk.Canvas(scroll_container, bg=BG_CARD, highlightthickness=0, height=200)  # Canvas widget
        scrollbar_break = tk.Scrollbar(scroll_container, orient="vertical", command=canvas_break.yview)  # Scrollbar widget
        scroll_frame_break = tk.Frame(canvas_break, bg=BG_CARD)  # Inner container frame inside Canvas window
        
        scroll_frame_break.bind("<Configure>", lambda e: canvas_break.configure(scrollregion=canvas_break.bbox("all")))  # Update scroll boundaries
        canvas_break.create_window((0, 0), window=scroll_frame_break, anchor="nw")  # Create canvas window
        canvas_break.configure(yscrollcommand=scrollbar_break.set)  # Map scroll callbacks
        
        canvas_break.pack(side="left", fill="both", expand=True)  # Pack canvas
        scrollbar_break.pack(side="right", fill="y")  # Pack scrollbar
        
        # Render Collapsible items for each participant
        for name in self.participant_names:  # Iterate over all participant names list
            item_border = tk.Frame(scroll_frame_break, bg=BORDER, padx=1, pady=1)  # Card border frame container
            item_border.pack(fill="x", pady=4, expand=True)  # Pack card border frame container
            
            item_card = tk.Frame(item_border, bg=BG_CARD, padx=10, pady=8)  # Card content frame
            item_card.pack(fill="x")  # Pack content frame
            
            # Collapsible Details frame containing criteria bars
            details_f = tk.Frame(item_card, bg=BG_CARD)  # Criteria container frame
            
            # Click header row frame container
            header = tk.Frame(item_card, bg=BG_CARD, cursor="hand2")  # Clickable header frame
            header.pack(fill="x")  # Pack header
            
            header_title = tk.Label(header, text=f"{name}'s Performance Breakdown ▾", font=("Segoe UI", 11, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Title text label
            header_title.pack(side="left")  # Pack title text label on left side of header
            
            # Closure function to bind toggle clicks safely
            def make_toggle_handler(df=details_f, hl=header_title, n=name):  # Keep local state references
                return lambda e: self.toggle_breakdown_visibility(df, hl, n)  # Call toggle method
                
            header.bind("<Button-1>", make_toggle_handler())  # Bind click event on header frame
            header_title.bind("<Button-1>", make_toggle_handler())  # Bind click event on label widget
            
            # Pre-render grading bars inside Collapsible Details frame
            for crit in CRITERIA:  # Loop through criteria constants list
                crit_val = self.participant_scores[name].get(crit, 3)  # Get rating value or default to 3
                
                crit_row = tk.Frame(details_f, bg=BG_CARD, pady=2)  # Container row frame
                crit_row.pack(fill="x", anchor="w")  # Pack row frame
                
                lbl = tk.Label(crit_row, text=crit, font=("Segoe UI", 9, "bold"), fg=TEXT_MID, bg=BG_CARD, width=12, anchor="w")  # Criteria label widget
                lbl.pack(side="left")  # Pack criteria label widget
                
                # Progress score bar track
                track = tk.Frame(crit_row, bg=BG_PRIMARY, height=8, width=100)  # Outer track frame container
                track.pack_propagate(False)  # Lock height and width configurations
                track.pack(side="left", padx=10)  # Pack track frame
                
                # Progress score bar fill
                fill_color = BTN_SUCCESS if crit_val >= 4 else (BTN_PRIMARY if crit_val >= 3 else BTN_NEUTRAL)  # Dynamic color mapping
                fill = tk.Frame(track, bg=fill_color, height=8, width=0)  # Set starting width to 0 for expansion animation
                fill.pack(side="left")  # Pack fill frame aligned left
                
                # Store target width in details frame configurations dynamically
                fill.target_width = int((crit_val / 5.0) * 100)  # Convert rating out of 100 pixels total
                fill.fill_reference = fill  # Store reference in widget details
                
        # Card 2: Special Session Awards Card
        awards_border, awards_card = create_card(right_panel, accent_color=GOLD)  # White card with gold top strip
        awards_border.pack(fill="x", pady=(0, 15))  # Pack awards card
        
        awards_lbl = tk.Label(awards_card, text="Special Session Awards", font=("Segoe UI", 12, "bold"), fg=TEXT_DARK, bg=BG_CARD)  # Header label
        awards_lbl.pack(anchor="w", pady=(0, 10))  # Pack header label
        
        awards_row = tk.Frame(awards_card, bg=BG_CARD)  # Row frame containing badge cards
        awards_row.pack(fill="x")  # Pack row frame
        
        # Badge 1: Best Opener
        b1_border, b1_card = create_card(awards_row, bg_color=BG_ACCENT3)  # Peach card
        b1_border.pack(side="left", fill="x", expand=True, padx=(0, 5))  # Pack badge card
        b1_title = tk.Label(b1_card, text="🥇 Best Opener", font=("Segoe UI", 9, "bold"), fg=GOLD, bg=BG_ACCENT3)  # Gold title label widget
        b1_title.pack()  # Pack title label widget
        b1_val = tk.Label(b1_card, text=self.awards["best_opener"], font=("Segoe UI", 10, "bold"), fg=TEXT_DARK, bg=BG_ACCENT3)  # Winner name text label widget
        b1_val.pack()  # Pack winner name label widget
        
        # Badge 2: Most Active
        b2_border, b2_card = create_card(awards_row, bg_color=BG_ACCENT2)  # Mint card
        b2_border.pack(side="left", fill="x", expand=True, padx=5)  # Pack badge card
        b2_title = tk.Label(b2_card, text="💬 Most Active", font=("Segoe UI", 9, "bold"), fg=BTN_SUCCESS, bg=BG_ACCENT2)  # Green title label widget
        b2_title.pack()  # Pack title label widget
        b2_val = tk.Label(b2_card, text=self.awards["most_active"], font=("Segoe UI", 10, "bold"), fg=TEXT_DARK, bg=BG_ACCENT2)  # Winner name text label widget
        b2_val.pack()  # Pack winner name label widget
        
        # Badge 3: Best Conclusion
        b3_border, b3_card = create_card(awards_row, bg_color=BG_ACCENT1)  # Lavender card
        b3_border.pack(side="left", fill="x", expand=True, padx=(5, 0))  # Pack badge card
        b3_title = tk.Label(b3_card, text="🏁 Best Conclusion", font=("Segoe UI", 9, "bold"), fg=BTN_PRIMARY, bg=BG_ACCENT1)  # Violet title label widget
        b3_title.pack()  # Pack title label widget
        b3_val = tk.Label(b3_card, text=self.awards["best_conclusion"], font=("Segoe UI", 10, "bold"), fg=TEXT_DARK, bg=BG_ACCENT1)  # Winner name text label widget
        b3_val.pack()  # Pack winner name label widget
        
        # Bottom Button Row Navigation Frame
        bottom_btns = tk.Frame(right_panel, bg=BG_PRIMARY)  # Frame matching primary background
        bottom_btns.pack(fill="x")  # Pack frame
        
        # Go Home Button
        home_btn = make_button(bottom_btns, "🏠 Go Home", BTN_NEUTRAL, self.reset_to_home, width=12)  # Reusable neutral button call
        home_btn.pack(side="left")  # Pack go home button
        
        # Start New Session Button
        new_sess_btn = make_button(bottom_btns, "🔁 New Session", BTN_SUCCESS, self.reset_to_setup, width=15)  # Reusable success button call
        new_sess_btn.pack(side="left", padx=15)  # Pack new session button next to home button
        
        # Save Session Button
        save_btn = make_button(bottom_btns, "💾 Save Session", BTN_PRIMARY, self.save_session_report, width=15)  # Reusable primary button call
        save_btn.pack(side="right")  # Pack save session button on right

    # =====================================================================
    # RESULTS HELPER: SCORE BAR GROW ANIMATION
    # =====================================================================
    def animate_progress_bars(self, fill_frame, target_width, current_width=0):  # Method to animate progress bar width growth
        if current_width < target_width:  # Check if current width is less than target width
            current_width += max(2, int(target_width / 8))  # Increment width in steps
            if current_width > target_width:  # Guard against overshooting target width
                current_width = target_width  # Cap at target width
            fill_frame.config(width=current_width)  # Update frame width config
            self.root.after(30, lambda: self.animate_progress_bars(fill_frame, target_width, current_width))  # Schedule next frame update in 30ms

    # =====================================================================
    # RESULTS HELPER: COLLAPSIBLE TOGGLE DETAILS MANAGER
    # =====================================================================
    def toggle_breakdown_visibility(self, details_frame, header_label, name):  # Method to show/hide breakdown grids
        if details_frame.winfo_viewable():  # Check if details grid is currently visible
            details_frame.pack_forget()  # Remove details grid from card packing
            header_label.config(text=f"{name}'s Performance Breakdown ▾")  # Update arrows indicator text label
        else:  # If details grid is currently collapsed
            details_frame.pack(fill="x", pady=(10, 5))  # Pack details grid below header row
            header_label.config(text=f"{name}'s Performance Breakdown ▴")  # Update arrows indicator text label
            
            # Animate the criteria progress bars inside expanded details pane
            for widget in details_frame.winfo_children():  # Loop through criteria rows inside frame
                for subwidget in widget.winfo_children():  # Loop through subwidgets of criteria row
                    if isinstance(subwidget, tk.Frame) and hasattr(subwidget, 'pack_propagate') and not subwidget.pack_propagate():  # Find track bar frame
                        for bar in subwidget.winfo_children():  # Find inner progress fill frame
                            if hasattr(bar, 'target_width'):  # Check if target width attribute is present
                                bar.config(width=0)  # Reset bar width back to 0
                                self.animate_progress_bars(bar, bar.target_width)  # Trigger width growth animation

    # =====================================================================
    # RESULTS HELPER: SAVE SESSION FILE EXPORTER
    # =====================================================================
    def save_session_report(self):  # Method to export session results to a text file
        try:  # Guard file write operations from crashes
            with open("gd_session_results.txt", "w", encoding="utf-8") as file:  # Open text file in write mode
                file.write("=========================================\n")  # Write header separator
                file.write("      GD ARENA SESSION RESULTS REPORT\n")  # Write main report title
                file.write("=========================================\n\n")  # Write header separator
                file.write(f"Session Timestamp: {self.session_time}\n")  # Write execution timestamp
                file.write(f"Category: {self.selected_category}\n")  # Write topic category
                file.write(f"Topic: {self.selected_topic}\n\n")  # Write active discussion topic
                
                file.write("-----------------------------------------\n")  # Write divider line
                file.write("           SESSION LEADERBOARD\n")  # Write leaderboard title
                file.write("-----------------------------------------\n")  # Write divider line
                for rank, name in enumerate(self.ranked_participants, start=1):  # Loop through sorted rankings
                    total = sum(self.participant_scores[name].values())  # Calculate score sums
                    file.write(f"{rank}. {name} - Total Score: {total}/25\n")  # Write ranking line
                    
                file.write("\n-----------------------------------------\n")  # Write divider line
                file.write("             SESSION AWARDS\n")  # Write awards title
                file.write("-----------------------------------------\n")  # Write divider line
                file.write(f"Best Speaker: {self.awards['best_speaker']}\n")  # Write Best Speaker winner
                file.write(f"Most Active: {self.awards['most_active']}\n")  # Write Most Active winner
                file.write(f"Best Opener: {self.awards['best_opener']}\n")  # Write Best Opener winner
                file.write(f"Best Conclusion: {self.awards['best_conclusion']}\n\n")  # Write Best Conclusion winner
                
                file.write("-----------------------------------------\n")  # Write divider line
                file.write("       DETAILED INDIVIDUAL EVALUATIONS\n")  # Write evaluation title
                file.write("-----------------------------------------\n")  # Write divider line
                for name in self.participant_names:  # Iterate over all participant names list
                    file.write(f"\nParticipant: {name}\n")  # Write name header line
                    file.write("Criteria Scores:\n")  # Write scores label line
                    for crit, val in self.participant_scores[name].items():  # Iterate over criteria and rating scores
                        file.write(f"  - {crit}: {val}/5\n")  # Write criteria item and score value
                    file.write("Notes/Points Made:\n")  # Write notes label line
                    points = self.participant_responses.get(name, "").strip()  # Retrieve notes string
                    points_str = points if points else "No points recorded."  # Fallback default value if notes string is empty
                    file.write(f"  \"{points_str}\"\n")  # Write recorded speaking points
                    
                file.write("\n=========================================\n")  # Write footer separator
                file.write("Report compiled and generated by GD Arena.\n")  # Write footer text
                
            messagebox.showinfo("Success", "Session report successfully exported to 'gd_session_results.txt'!")  # Display success alert popup dialog
        except Exception as e:  # Execute in case of file writing exceptions
            messagebox.showerror("Error", f"Failed to save report: {str(e)}")  # Display error alert popup dialog showing cause

    # =====================================================================
    # RESULTS HELPER: VARIABLE RESET AND SCREEN TRANSITIONS
    # =====================================================================
    def reset_to_setup(self):  # Method to reset variables and return to setup screen
        self.participant_names.clear()  # Clear names list
        self.turn_order.clear()  # Clear turn sequence list
        self.current_speaker_index = 0  # Reset speaker index counter
        self.selected_topic = ""  # Clear selected topic string
        self.participant_scores.clear()  # Clear scores dictionary
        self.participant_responses.clear()  # Clear notes responses dictionary
        self.show_screen(self.build_setup_screen)  # Navigate to Setup screen layout

    def reset_to_home(self):  # Method to reset variables and return to home screen
        self.participant_names.clear()  # Clear names list
        self.turn_order.clear()  # Clear turn sequence list
        self.current_speaker_index = 0  # Reset speaker index counter
        self.selected_topic = ""  # Clear selected topic string
        self.participant_scores.clear()  # Clear scores dictionary
        self.participant_responses.clear()  # Clear notes responses dictionary
        self.show_screen(self.build_home_screen)  # Navigate to Home screen layout

# =====================================================================
# SYSTEM ENTRY POINT
# =====================================================================
if __name__ == "__main__":  # Check if execution started directly (main entry point)
    window = tk.Tk()  # Instantiate main Tkinter window context class
    app = GDArenaApp(window)  # Instantiate GDArenaApp controller passing window context reference
    window.mainloop()  # Start Tkinter main event listener loop to execute application UI
